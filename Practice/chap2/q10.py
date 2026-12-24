"""Question 10: Slice the word

Commit title: Q10: Practise string slicing
Ask for a word. If it has fewer than 3 characters, print Word too short. Otherwise, print its first three letters,  
its last three letters and the word reversed."""


word = input("Enter any word: ")
word = word.lower()
if len(word)<3 :
    print("word is less then three:")
else :
    print("the word", word)
    print("the first three letter of the word: ", word[0:3])
    print("Last three ltter of the word", word[-3 :])
    print(" WHole word in reverse", word[::-1])