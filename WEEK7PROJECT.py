class Word:
    def __init__(self, user):
        self.user = user
        
    def word_count(self, word):
        length = len(word)
        print(f"{self.user} length of {word} is: {length}")
        return len(word.split())
        
    def longest_word(self, sentence):
        result = max([word for word in sentence.split()], key=len)
        print(f"{self.user} the longest word is: {result}")
        return result
        
    def check_bad_word(self, sentence):
        bad_word = ["stupid", "fuck", "mad", "bully"]
        result = [word for word in sentence.split().lower() if word in bad_word]
        print(f"bad word found {result}")
        return result


a = Word("AHMAD")

a.word_count("unittest")
a.longest_word("i love programming")
a.check_bad_word("i love you stupid boy fuck you mad man")

