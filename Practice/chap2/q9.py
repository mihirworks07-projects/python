""""Question 9: Count and check

Commit title: Q9: Check sentence type

Ask for a sentence. Print its type based on its last character."""

sentence = input("Enter the Sentence: ")
sentence = sentence.lower()
if sentence.endswith("?") and sentence[-1]:
    print("It is an question")
elif sentence.endswith("!") and sentence[-1] :
    print("It is an exlamatiory")
else:
    print("Sentence is normal")
