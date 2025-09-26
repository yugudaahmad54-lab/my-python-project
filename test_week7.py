import unittest
from WEEK7PROJECT import Word

class TestWord(unittest.TestCase):
    
    def setUp(self):
        self.word = Word("Tester")
        
        
    def test_word_count(self):
        self.assertEqual(self.word.word_count("hello world"), 2)
        self.assertEqual(self.word.word_count("i am learning python"), 4)
        self.assertEqual(self.word.word_count("one"), 1)
        
    def test_longest_word(self):
        self.assertEqual(self.word.longest_word("i love programming"), "programming")
        self.assertEqual(self.word.longest_word("i enjoy learning unittests"), "unittests")
        self.assertEqual(self.word.longest_word("i will become a good backend engineer"), "engineer")
        
    def test_bad_word(self):
        self.assertEqual(self.word.check_bad_word("I hate bully"), ["bully"])
        self.assertEqual(self.word.check_bad_word("don't use the word fuck"), ["fuck"])
        self.assertEqual(self.word.check_bad_word("don't insult someone stupid"), ["stupid"])
        
        
if __name__ == "__main__":
    unittest.main()