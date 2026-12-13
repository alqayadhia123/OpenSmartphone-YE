import unittest
from unittest.mock import Mock, patch
from opensmartphone.modem_manager import list_modems

class ModemManagerProbeTests(unittest.TestCase):
    @patch("opensmartphone.modem_manager.shutil.which", return_value=None)
    def test_missing_mmcli_is_blocked(self, _which):
        self.assertEqual(list_modems()["status"], "blocked")

    @patch("opensmartphone.modem_manager.subprocess.run")
    @patch("opensmartphone.modem_manager.shutil.which", return_value="/usr/bin/mmcli")
    def test_uses_read_only_list_command(self, _which, run):
        run.return_value = Mock(returncode=0, stdout="/org/freedesktop/ModemManager1/Modem/0 [demo]", stderr="")
        result = list_modems()
        self.assertEqual(result["status"], "ok")
        self.assertEqual(run.call_args.args[0], ["/usr/bin/mmcli", "-L"])

if __name__ == "__main__":
    unittest.main()
