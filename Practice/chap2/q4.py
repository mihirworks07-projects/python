""" Question 5: Vowel or consonant
Ask for one letter. Print Vowel if it's a, e, i, o or u, otherwise print Consonant. Capitals should work too. 
If the user types more or less than one character, print Enter one letter."""

letter = str(input("Enter an Letter: "))
letter = letter.lower()
vovels = "aeiou"
if len(letter)!= 1:
    print("Enter one letter: ")
elif letter in vovels :
    print("The letter is an vovels: ")
else:
    print("The entered letter is an consonant")
# Topic: password strength

# Topic: password strength

# Topic: password strength

# Topic: vowel or consonant
