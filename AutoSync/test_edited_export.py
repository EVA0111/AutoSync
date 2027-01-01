"""Exports from Preview & Edit: plans with accented paths, deep folders, and source audio that ends early."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

import autosync
import visual_core as vc

ROOT = Path(autosync.__file__).parent


def samples(path):
    raw = subprocess.run([vc.binary('ffmpeg'), '-v', 'error', '-i', str(path), '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


class EditedExport(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True); self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name).resolve()

    def tone(self, path, seconds):
        subprocess.run([vc.binary('ffmpeg'), '-v', 'error', '-f', 'lavfi', '-i', f'sine=440:duration={seconds}:sample_rate=48000',
                        str(path)], check=True)
        return str(path)

    def plan(self, audio, duration, speed=1., **extra):
        return dict(audio=audio, audio_stream=0, duration=duration, review=[], **extra,
                    segments=[dict(kind='audio', target_start=0., target_end=duration, source_start=0., speed=speed)])

    def export(self, folder, plan):
        # Written like the editor does: UTF-8, accents not escaped.
        file = folder / 'plan.json'; file.write_text(json.dumps(plan, ensure_ascii=False), encoding='utf-8')
        # Windows reads text with a legacy encoding unless told otherwise, which garbles
        # accents. Turn every file opened without an explicit encoding into an error.
        return subprocess.run([sys.executable, '-X', 'warn_default_encoding', '-W', 'error::EncodingWarning',
                               str(ROOT / 'autosync.py'), '--render-plan', str(file)],
                              env={**os.environ, 'PYTHONIOENCODING': 'utf-8'}, capture_output=True, text=True, encoding='utf-8')

    def test_accented_and_special_names(self):
        folder = self.dir / "Épisode 1 – L'été [日本] #1 & 100%"; folder.mkdir()
        r = self.export(folder, self.plan(self.tone(folder / 'dub é.flac', 2), 2.))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue((folder / 'synced.flac').is_file())

    def test_deep_folder(self):
        folder = self.dir
        while len(str(folder)) < 300: folder = folder / 'A folder with a fairly long name'
        long = Path('\\\\?\\' + str(folder)) if os.name == 'nt' else folder
        long.mkdir(parents=True)
        plan = self.plan(self.tone(self.dir / 's.flac', 2), 2.)
        (long / 'plan.json').write_text(json.dumps(plan), encoding='utf-8')
        # Passed without the prefix, as the desktop app does.
        r = subprocess.run([sys.executable, str(ROOT / 'autosync.py'), '--render-plan', str(folder / 'plan.json')],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue((long / 'synced.flac').is_file())

    def test_long_windows_paths_get_the_extended_prefix(self):
        deep = '\\'.join(['folder name'] * 20)
        self.assertEqual(autosync.extended_path('C:\\' + deep, 'nt'), '\\\\?\\C:\\' + deep)
        self.assertEqual(autosync.extended_path('\\\\nas\\tv\\' + deep, 'nt'), '\\\\?\\UNC\\nas\\tv\\' + deep)
        self.assertEqual(autosync.extended_path('\\\\?\\C:\\' + deep, 'nt'), '\\\\?\\C:\\' + deep)
        self.assertEqual(autosync.extended_path('C:\\short', 'nt'), 'C:\\short')
        self.assertEqual(autosync.extended_path('/' + 'x' * 300, 'posix'), '/' + 'x' * 300)

    def test_edited_clip_past_the_end_of_the_source_is_silent_there(self):
        for speed in (1., 1.25):
            with self.subTest(speed=speed):
                out = Path(tempfile.mkdtemp(dir=self.dir))
                plan = self.plan(self.tone(out / 's.flac', 5), 7., speed, editor_revision=1)
                x = samples(autosync.render(plan, out, False))
                end = round(5 / speed * 48000)
                self.assertEqual(len(x), 7 * 48000)
                self.assertGreater(np.abs(x[end - 4800:end - 1200]).max(), .05)
                self.assertLess(np.abs(x[end + 1200:]).max(), 1e-3)

    def test_edited_clip_wholly_past_the_source_is_silent(self):
        plan = self.plan(self.tone(self.dir / 's.flac', 5), 7., editor_revision=1)
        plan['segments'] = [dict(kind='audio', target_start=0., target_end=4., source_start=0., speed=1.),
                            dict(kind='audio', target_start=4., target_end=7., source_start=6., speed=1.)]
        x = samples(autosync.render(plan, self.dir, False, True))   # as the editor exports
        self.assertEqual(len(x), 7 * 48000)
        self.assertLess(np.abs(x[4 * 48000 + 1200:]).max(), 1e-3)

    def test_automatic_plan_still_refuses_to_pad(self):
        plan = self.plan(self.tone(self.dir / 's.flac', 5), 7.)
        with self.assertRaisesRegex(RuntimeError, 'too short|ends too early'): autosync.render(plan, self.dir, False)


if __name__ == '__main__':
    unittest.main()
