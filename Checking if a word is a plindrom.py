def is_palindrome(word):
    reversed_word = ""
    for char in word:
        reversed_word = char + reversed_word
    return word == reversed_word
word = input("Enter a word: ")
print("Is palindrome:", is_palindrome(word))