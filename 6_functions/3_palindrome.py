word1 = "madam";

#string reverse
word2 =  "".join(reversed(word1));

#string reverse using slicing
word3 = word1[::-1]

def is_palindrome(word):
    return word.casefold() == word[::-1].casefold()

def is_sentence_palindrome(sentence):
    string =""
    for char in sentence:
        if char.isalnum():
            string += char
    return is_palindrome(string)

sentence = input("Enter a sentence: ")
print(is_sentence_palindrome(sentence))