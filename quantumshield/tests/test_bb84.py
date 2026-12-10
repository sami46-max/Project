import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import bb84, crypto_utils


class TestBB84(unittest.TestCase):
    def test_no_eve_low_error_and_accepted(self):
        for _ in range(30):
            r = bb84.run_bb84(512, eve=False)
            self.assertEqual(r["qber"], 0.0)
            self.assertTrue(r["accepted"])
            self.assertEqual(r["alice_key"], r["bob_key"])

    def test_eve_detected_almost_always(self):
        detected = sum(not bb84.run_bb84(512, eve=True)["accepted"] for _ in range(200))
        self.assertGreaterEqual(detected, 195)

    def test_eve_qber_near_25_percent(self):
        avg = sum(bb84.run_bb84(2048, eve=True)["qber"] for _ in range(30)) / 30
        self.assertTrue(0.20 < avg < 0.30, avg)

    def test_encrypt_decrypt_roundtrip(self):
        key = [1, 0, 1, 1] * 40
        self.assertEqual(crypto_utils.decrypt(key, crypto_utils.encrypt(key, "hi Bob")), "hi Bob")

    def test_wrong_key_fails(self):
        token = crypto_utils.encrypt([1, 0] * 80, "secret")
        self.assertIsNone(crypto_utils.decrypt([0, 1] * 80, token))


if __name__ == "__main__":
    unittest.main()
