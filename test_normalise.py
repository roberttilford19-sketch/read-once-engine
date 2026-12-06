import unittest
from common import normalise, dedupe_key

class T(unittest.TestCase):
    def test_capital_ae(self):
        self.assertEqual(normalise("Æther"), "aether")
        self.assertEqual(normalise("æther"), "aether")
        self.assertEqual(normalise("AETHER"), "aether")
    def test_capital_oe(self):
        self.assertEqual(normalise("Œuvre"), "oeuure")
    def test_long_s(self):
        self.assertEqual(normalise("ſeen"), "seen")
    def test_accents_and_case(self):
        self.assertEqual(normalise("Café"), "cafe")
    def test_uv_ij(self):
        self.assertEqual(normalise("Have"), normalise("Haue"))
        self.assertEqual(normalise("Jesus"), "iesus")
    def test_whitespace(self):
        self.assertEqual(normalise("a  b\n\nc "), "a b c")
    def test_dedupe_volumes_differ(self):
        self.assertNotEqual(dedupe_key("History of England, vol. 1", "Hume"), dedupe_key("History of England, vol. 2", "Hume"))
    def test_dedupe_spelling_variants_match(self):
        self.assertEqual(dedupe_key("The Haue of Kings", "Browne, John"), dedupe_key("The Have of Kings", "Browne, John"))
    def test_dedupe_untitled_not_collapsed(self):
        self.assertNotEqual(dedupe_key("", "", "a1"), dedupe_key("", "", "b2"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
