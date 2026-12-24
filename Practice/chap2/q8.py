"""Question 8: Phone number check

Commit title: Q8: Validate phone number
Ask for a phone number. Print Valid number only if it has exactly 10 characters and 
all of them are digits. Otherwise, print Invalid number."""

a = input("Enter Phone Number: ")

if (a.isdigit()  and len(a)== 10) :
    print("Valid phone munber")
else :
    print("invalid phone number")