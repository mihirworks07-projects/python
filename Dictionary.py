# Dictionary:
dict = {                   # Every dicitonary will start from {}.
    "name" : "Mihir",     # Here we have created an dictionary incl  name, marks, grade.
    "Marks": "85",         # to end any dictionary we need to add  (,) to it.
    "Grade" : "A"
}
dict["name"]  = "Mihir Bhavsar" # with the use of (dict[""]), we can modify any values in the following Dictionary
dict["Marks"] = "96"
print(dict )
#_______________________________________________________________________________________________________________________________
# Nested dictionry:\
students = {
        "Subjects" : {                               #Here, we have used Nested Dictiuonary with Subject adn grades                                           
            "Phy" : 98,                                 # Remember always to use Comma(,) to seperate two elemnts in the dictionary 
            "chem" :88,                 
            "Maths" : 67
        } ,  # => (,)        
        "Grade": {
            "Phy": "A" ,
            "chem" :" B",
            "Maths": "D"
        }

}
print(students)
#________________________________________________________________________________________________________________________________________
#Practice the nested dictionary

dict = {
    "Name" : "Mihir",
    "Age": "20",
    "College Sub" : {
        "Phy":" 87",
        "chem":" 90",
        "Maths":" 97",
    },
    "Grade" : {
        "Phy":" A",
        "chem":" A",
        "Maths":" A",
    } 
}
print(dict)
