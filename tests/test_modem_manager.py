import json, unittest
from unittest.mock import Mock, patch
from opensmartphone.modem_manager import inspect_modem, list_modems

class ModemManagerProbeTests(unittest.TestCase):
    @patch("opensmartphone.modem_manager.shutil.which",return_value=None)
    def test_missing_mmcli_is_blocked(self,_): self.assertEqual(list_modems()["status"],"blocked")
    @patch("opensmartphone.modem_manager.subprocess.run")
    @patch("opensmartphone.modem_manager.shutil.which",return_value="/usr/bin/mmcli")
    def test_uses_read_only_list_command(self,_,run):
        run.return_value=Mock(returncode=0,stdout="/org/freedesktop/ModemManager1/Modem/0 [demo]",stderr="")
        self.assertEqual(list_modems()["status"],"ok"); self.assertEqual(run.call_args.args[0],["/usr/bin/mmcli","-L"])
    def test_rejects_non_numeric_index_before_execution(self):
        with self.assertRaisesRegex(ValueError,"non-negative integer"): inspect_modem("0; reboot")
    @patch("opensmartphone.modem_manager.subprocess.run")
    @patch("opensmartphone.modem_manager.shutil.which",return_value="/usr/bin/mmcli")
    def test_inspect_uses_read_only_json_and_filters_identifiers(self,_,run):
        payload={"modem":{"generic":{"state":"registered","registration-state":"home","operator-name":"ExampleNet","access-technologies":"lte","signal-quality":{"value":76,"recent":True},"equipment-identifier":"IMEI-SECRET","sim":"ICCID-SECRET"}}}
        run.return_value=Mock(returncode=0,stdout=json.dumps(payload),stderr="")
        result=inspect_modem(2); self.assertEqual(run.call_args.args[0],["/usr/bin/mmcli","-m","2","-J"])
        self.assertEqual(result["registration"],"home"); self.assertEqual(result["signal_quality_percent"],76)
        self.assertNotIn("IMEI-SECRET",json.dumps(result)); self.assertNotIn("ICCID-SECRET",json.dumps(result))
        self.assertEqual(result["evidence_level"],"BENCH_PARTIAL")
    @patch("opensmartphone.modem_manager.subprocess.run")
    @patch("opensmartphone.modem_manager.shutil.which",return_value="/usr/bin/mmcli")
    def test_invalid_json_is_error(self,_,run):
        run.return_value=Mock(returncode=0,stdout="not-json",stderr=""); self.assertEqual(inspect_modem(0)["status"],"error")
    @patch("opensmartphone.modem_manager.subprocess.run")
    @patch("opensmartphone.modem_manager.shutil.which",return_value="/usr/bin/mmcli")
    def test_mmcli_failure_is_not_pass(self,_,run):
        run.return_value=Mock(returncode=1,stdout="",stderr="No modem"); self.assertEqual(inspect_modem(0)["status"],"error")

if __name__=="__main__": unittest.main()
