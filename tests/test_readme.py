"""Static checks for the README Quickstart; nothing here runs PowerShell."""

import re
import unittest
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"


class QuickstartTests(unittest.TestCase):
    def test_quickstart_windows_commands_mirror_posix(self):
        text = README.read_text(encoding="utf-8")
        quickstart = text.split("\n## Quickstart\n", 1)[1].split("\n## ", 1)[0]
        console = re.search(r"```console\n(.*?)```", quickstart, re.S)
        windows = re.search(r"```powershell\n(.*?)```", quickstart, re.S)
        self.assertIsNotNone(windows, "Quickstart has no PowerShell block")
        posix = [line[2:] for line in console[1].splitlines() if line.startswith("$ ")]
        expected = [
            re.sub(r"^cp (\S+) ", r"Copy-Item \1 ", line).replace("echo $?", "echo $LASTEXITCODE")
            for line in posix
        ]
        self.assertEqual(windows[1].splitlines(), expected)


if __name__ == "__main__":
    unittest.main()
