#Conditional Statement.
# 1) Traffic light Program:

"""

light = input (" Enter the colour of the light: ")
if light == "red":
    print("Stop the Vehicle")
elif light == "yellow":
    print("Ready the Vehicle to go")
elif light == "green":
    print("the Vehicle can go")
else:
    print("Invalid light colour")

    """ 
# 2) Program to check the grades of the student:

"""

marks = int (input("Enter the marks of the student : "))
if (marks >= 90):
    print("The grade of the student is A")
elif( marks >= 80  and  marks <90):
    print(" the grade of the student is  B")
elif( marks>=70 and marks < 80):
    print("the grade of the student is C")
elif(marks>= 60 and marks <70):
    print("the grade of the student is D")
else:
    print(" The grade of the student is F")
    
    """
# 3) Question: Write a program to check the gender and age of the person :
# Print Output for the Following Conditions
# Age =5 and Genader = Male
# Age = 4 and Genader = Female
Age = int(input("Enter the age of the person :"))
Gender  = input("Enter the gender of the person :")
if ((Age == 1 or Age == 2) and Gender == "Male" ):
    print("The age and the gender of the person is:", Age, Gender)
elif ((Age ==3 or Age == 4)and Gender == "Female"):
    print("The age and the gender of the person is:", Age, Gender)
elif ((Age == 5 or Age == 6) and Gender == "Male"):
    print("The age and the gender of the person is:", Age, Gender)

else:
    print("The age and the gender of the person is invlid:")