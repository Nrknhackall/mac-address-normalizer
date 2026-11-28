import unittest

from mac_address_normalizer import details, format_address, parse_address


class MacAddressTests(unittest.TestCase):
    def test_parse_plain(self):
        self.assertEqual(parse_address("001122AABBCC"), bytes.fromhex("001122AABBCC"))

    def test_parse_colon(self):
        self.assertEqual(parse_address("00:11:22:aa:bb:cc"), bytes.fromhex("001122AABBCC"))

    def test_parse_hyphen(self):
        self.assertEqual(parse_address("00-11-22-AA-BB-CC"), bytes.fromhex("001122AABBCC"))

    def test_parse_dotted(self):
        self.assertEqual(parse_address("0011.22aa.bbcc"), bytes.fromhex("001122AABBCC"))

    def test_format_colon(self):
        self.assertEqual(format_address(bytes.fromhex("001122AABBCC")), "00:11:22:AA:BB:CC")

    def test_format_hyphen(self):
        self.assertEqual(format_address(bytes.fromhex("001122AABBCC"), "hyphen"), "00-11-22-AA-BB-CC")

    def test_format_dot(self):
        self.assertEqual(format_address(bytes.fromhex("001122AABBCC"), "dot"), "0011.22AA.BBCC")

    def test_format_plain(self):
        self.assertEqual(format_address(bytes.fromhex("001122AABBCC"), "plain"), "001122AABBCC")

    def test_rejects_short_address(self):
        with self.assertRaises(ValueError):
            parse_address("00:11:22:33:44")

    def test_rejects_mixed_delimiters(self):
        with self.assertRaises(ValueError):
            parse_address("00:11-22:33-44:55")

    def test_rejects_non_hex(self):
        with self.assertRaises(ValueError):
            parse_address("00:11:22:33:44:GG")

    def test_identifies_multicast(self):
        self.assertTrue(details(bytes.fromhex("010000000001"))["multicast"])

    def test_identifies_local_address(self):
        self.assertTrue(details(bytes.fromhex("020000000001"))["locally_administered"])

    def test_broadcast_flags(self):
        result = details(b"\xff" * 6)
        self.assertTrue(result["broadcast"])
        self.assertTrue(result["multicast"])

    def test_all_zero_flag(self):
        self.assertTrue(details(bytes(6))["all_zero"])


if __name__ == "__main__":
    unittest.main()
