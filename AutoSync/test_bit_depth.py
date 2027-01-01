"""Synced FLAC bit depth: matches the source by default, 16 or 24 on request (autosync.render, CLI, desktop)."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
from scipy.io import wavfile

import autosync
import visual_core as vc
from gui_config import MODES, build_command

SR = 48000


def stream(path):
    return next(s for s in vc.probe(path)['streams'] if s['codec_type'] == 'audio')


def decode(path, fmt, dtype):
    raw = subprocess.run([vc.binary('ffmpeg'), '-v', 'error', '-i', str(path), '-f', fmt, '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype).reshape(-1, 2)


class RenderBitDepth(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.pcm = (np.random.default_rng(5).standard_normal((2 * SR, 2)) * 3000).astype(np.int16)
        self.pcm[SR // 2:SR] = 0
        wavfile.write(self.dir / 's16.wav', SR, self.pcm)

    def plan(self, name='s16.wav', **segment):
        return dict(duration=2., audio=str(self.dir / name), audio_stream=0, review=[],
                    segments=[dict(kind='audio', target_start=0., target_end=2., source_start=0., speed=1., **segment)])

    def render(self, plan, **kw):
        out = Path(tempfile.mkdtemp(dir=self.dir))
        return autosync.render(plan, out, False, **kw)

    def encode(self, name, *codec):
        subprocess.run([vc.binary('ffmpeg'), '-v', 'error', '-y', '-i', str(self.dir / 's16.wav'), *codec,
                        str(self.dir / name)], check=True)
        return name

    def test_default_matches_the_source(self):
        for name, want in [('s16.wav', 's16'), (self.encode('s16.flac', '-c:a', 'flac'), 's16'),
                           (self.encode('s24.flac', '-c:a', 'flac', '-sample_fmt', 's32'), 's32'),
                           (self.encode('lossy.m4a', '-c:a', 'aac'), 's32')]:
            with self.subTest(name):
                self.assertEqual(stream(self.render(self.plan(name)))['sample_fmt'], want)

    def test_default_follows_the_chosen_track(self):
        name = 'two.mka'
        subprocess.run([vc.binary('ffmpeg'), '-v', 'error', '-i', str(self.dir / 's16.wav'), '-map', '0:a', '-map', '0:a',
                        '-c:a:0', 'pcm_s24le', '-c:a:1', 'pcm_s16le', str(self.dir / name)], check=True)
        for track, want in [(0, 's32'), (1, 's16')]:
            self.assertEqual(stream(self.render({**self.plan(name), 'audio_stream': track}))['sample_fmt'], want)

    def test_24_bit_on_request(self):
        s = stream(self.render(self.plan(), bit_depth=24))
        self.assertEqual((s['sample_fmt'], int(s['bits_per_raw_sample'])), ('s32', 24))

    def test_16_bit_source_is_bit_identical_and_smaller(self):
        big, small = self.render(self.plan(), bit_depth=24), self.render(self.plan(), bit_depth=16)
        self.assertEqual(stream(small)['sample_fmt'], 's16')
        np.testing.assert_array_equal(decode(small, 's16le', np.int16), self.pcm)
        self.assertLessEqual(small.stat().st_size, big.stat().st_size)

    def test_24_bit_source_is_dithered(self):
        # A tone below half a 16-bit step vanishes when rounded; dither keeps it.
        tone = .4 / 32768 * np.sin(2 * np.pi * 1000 * np.arange(2 * SR) / SR)
        wavfile.write(self.dir / 's24.wav', SR, np.repeat((tone * 2**31).astype(np.int32)[:, None], 2, 1))
        x = decode(self.render(self.plan('s24.wav'), bit_depth=16), 's16le', np.int16)[:, 0].astype(float)
        level = 2 * abs(np.mean(x * np.exp(-2j * np.pi * 1000 * np.arange(len(x)) / SR)))
        self.assertAlmostEqual(level, .4, delta=.05)

    def test_faded_samples_stay_within_dither_range(self):
        plan = self.plan(fade_in_ms=500)
        a = decode(self.render(plan, bit_depth=24), 'f32le', np.float32) * 32768
        b = decode(self.render(plan, bit_depth=16), 's16le', np.int16)
        self.assertLessEqual(np.abs(a - b).max(), 1.51)
        np.testing.assert_array_equal(b[SR:], self.pcm[SR:])

    def test_loud_samples_clip_instead_of_wrapping(self):
        np.array([1.5, -1.5, 1., .99999, -1.], np.float32).tofile(self.dir / 'f')
        autosync.write_pcm16(self.dir / 'f', self.dir / 'i')
        got = np.fromfile(self.dir / 'i', '<i2')
        self.assertEqual(got[[0, 1, 2, 4]].tolist(), [32767, -32768, 32767, -32768])
        self.assertGreater(got[3], 32760)

    def test_unsupported_depth_is_rejected(self):
        with self.assertRaises(ValueError): self.render(self.plan(), bit_depth=20)

    def test_desktop_bridge_saved_plan_uses_16_bit(self):
        file = self.dir / 'plan.json'; file.write_text(json.dumps(self.plan()))
        request = dict(task='Saved plan', values=dict(plan=str(file), bit_depth='16'))
        r = subprocess.run([sys.executable, str(Path(autosync.__file__).with_name('desktop_bridge.py'))],
                           input=json.dumps(request), capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(stream(self.dir / 'synced.flac')['sample_fmt'], 's16')

    def test_job_command_carries_depth(self):
        file = str(self.dir / 's16.wav')
        v = dict(source=file, target=file, audio='', reference='', out=str(self.dir / 'new'), mode=list(MODES)[0],
                 main_start='', main_end='', audio_only=False, video_codec='h264', video_preset='veryfast')
        for given, want in [({}, 'auto'), ({'bit_depth': '16'}, '16'), ({'bit_depth': '24'}, '24')]:
            cmd, _ = build_command({**v, **given}, 'Single episode')
            self.assertEqual(cmd[cmd.index('--bit-depth') + 1], want)
        with self.assertRaises(ValueError): build_command({**v, 'bit_depth': '20'}, 'Single episode')


if __name__ == '__main__':
    unittest.main()
