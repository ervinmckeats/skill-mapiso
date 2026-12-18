import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


class InstallTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)

    def cli(self, *args, ok=True):
        result = subprocess.run(
            [sys.executable, str(ROOT / 'install.py'), *args],
            cwd=self.home, capture_output=True,
            env=dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home)))
        self.assertEqual(result.returncode == 0, ok, result.stderr)

    def test_locations(self):
        for agent, folder in [('codex', '.agents'), ('claude', '.claude'),
                              ('gemini', '.gemini'), ('copilot', '.copilot')]:
            self.cli('--agent', agent)
            path = self.home / folder / 'skills/mapiso'
            self.assertTrue((path / 'SKILL.md').is_file())
            self.assertTrue((path / 'assets/template.html').is_file())

    def test_update(self):
        args = ('--dir', 'my skills')
        self.cli(*args, '--dry-run')
        root = self.home / 'my skills'
        self.assertFalse(root.exists())
        self.cli(*args)
        (root / 'mapiso/notes').write_text('keep')
        self.cli(*args, ok=False)
        self.cli(*args, '--update')
        with ZipFile(next(root.glob('*/previous.zip'))) as backup:
            self.assertEqual(backup.read('notes'), b'keep')

    def test_export(self):
        self.cli('--zip', 'export.zip')
        self.cli('--zip', 'export.zip', ok=False)
        with ZipFile(self.home / 'export.zip') as archive:
            self.assertEqual(set(archive.namelist()),
                             {'mapiso/SKILL.md', 'mapiso/assets/template.html'})
