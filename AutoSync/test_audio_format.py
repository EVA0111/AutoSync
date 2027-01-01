"""Synced audio as WAV: same samples as the FLAC, through the CLI, desktop jobs and video exports."""
import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import autosync
import visual_core as vc
from gui_config import MODES, build_command
from output_jobs import run_managed

ROOT = Path(autosync.__file__).parent


def ffmpeg(*args):
    return subprocess.run([vc.binary('ffmpeg'), '-v', 'error', '-nostdin', *map(str, args)], capture_output=True, check=True).stdout


def pcm(path):
    return ffmpeg('-i', path, '-map', '0:a:0', '-f', 's32le', '-')


class AudioFormat(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name).resolve()

    def plan(self, folder, codec='pcm_s16le', layout='stereo', **extra):
        folder.mkdir(); source = self.dir / f'{folder.name}.wav'
        ffmpeg('-f', 'lavfi', '-i', f'sine=440:duration=2:sample_rate=48000,aformat=channel_layouts={layout}', '-c:a', codec, source)
        file = folder / 'plan.json'
        file.write_text(json.dumps(dict(audio=str(source), audio_stream=0, duration=2., review=[], **extra,
            segments=[dict(kind='audio', target_start=0., target_end=2., source_start=0., speed=1., fade_in_ms=200)])), encoding='utf-8')
        return file

    def render(self, plan, *args):
        r = subprocess.run([sys.executable, str(ROOT / 'autosync.py'), '--render-plan', str(plan), *args], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return plan.parent

    def test_wav_holds_the_same_samples_as_flac(self):
        for name, codec, layout, want in [('a', 'pcm_s16le', 'stereo', 'pcm_s16le'), ('b', 'pcm_s24le', '5.1', 'pcm_s24le')]:
            with self.subTest(codec):
                flac = self.render(self.plan(self.dir / (name + '1'), codec, layout)) / 'synced.flac'
                folder = self.render(self.plan(self.dir / (name + '2'), codec, layout), '--audio-format', 'wav')
                wav = folder / 'synced.wav'
                info = vc.probe(wav)['streams'][0]
                self.assertEqual((info['codec_name'], info['channel_layout'] if layout == '5.1' else 'stereo'), (want, layout))
                self.assertEqual(pcm(wav), pcm(flac))
                self.assertFalse((folder / 'synced.flac').exists())

    def test_edited_video_export_with_wav(self):
        target = self.dir / 'target.mkv'
        ffmpeg('-f', 'lavfi', '-i', 'testsrc=s=160x90:r=25:d=3', '-c:v', 'libx264', target)
        kept = [dict(start=0, end=2, output_start=0, original_start=0, original_end=2)]
        folder = self.render(self.plan(self.dir / 'v', target_video=str(target),
                                       video_edits=dict(original_target_duration=3, removed=[], kept=kept)), '--audio-format', 'wav')
        self.assertTrue((folder / 'synced.wav').is_file())
        self.assertEqual([s['codec_type'] for s in vc.probe(folder / 'edited_episode.mkv')['streams']], ['video', 'audio'])

    def test_desktop_job_publishes_wav(self):
        out = self.dir / 'out'
        def runner(job):
            p = Path(job['values']['out']); p.mkdir(exist_ok=True); (p / 'synced.wav').write_bytes(b'x'); return 0
        with contextlib.redirect_stdout(io.StringIO()):
            code = run_managed({'output_dir': str(out), 'jobs': [{'task': 'Single episode', 'values': {'target': 'ep01.mkv'}}]}, runner)
        self.assertEqual(code, 0)
        self.assertTrue((out / 'ep01.synced.wav').is_file())

    def test_job_command_carries_format(self):
        file = self.dir / 's.wav'; file.write_bytes(b'x'); file = str(file)
        v = dict(source=file, target=file, audio='', reference='', out=str(self.dir / 'new'), mode=list(MODES)[0],
                 main_start='', main_end='', audio_only=False, video_codec='h264', video_preset='veryfast')
        for given, want in [({}, 'flac'), ({'audio_format': 'wav'}, 'wav')]:
            cmd, _ = build_command({**v, **given}, 'Single episode')
            self.assertEqual(cmd[cmd.index('--audio-format') + 1], want)
        with self.assertRaises(ValueError): build_command({**v, 'audio_format': 'mp3'}, 'Single episode')


if __name__ == '__main__':
    unittest.main()
