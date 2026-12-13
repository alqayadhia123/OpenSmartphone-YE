import unittest
from opensmartphone.modem import ModemState, Registration, scenario

class ModemModelTests(unittest.TestCase):
    def test_registered_scenario(self):
        state = scenario("registered")
        self.assertEqual(state.registration, Registration.REGISTERED)
        self.assertTrue(state.data_attached)
        self.assertEqual(state.to_dict()["registration"], "registered")

    def test_offline_scenario(self):
        state = scenario("offline")
        self.assertEqual(state.signal_percent, 0)
        self.assertFalse(state.data_attached)

    def test_rejects_invalid_signal(self):
        with self.assertRaises(ValueError):
            ModemState(Registration.REGISTERED, signal_percent=101)

    def test_rejects_data_without_registration(self):
        with self.assertRaises(ValueError):
            ModemState(Registration.NO_SERVICE, data_attached=True)

    def test_unknown_scenario(self):
        with self.assertRaises(ValueError):
            scenario("made-up")

if __name__ == "__main__":
    unittest.main()
