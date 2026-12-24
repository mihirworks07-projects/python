"""Question 8: File type check

Commit title: Q8: Identify file type

Ask for a file name. Print its type based on how it ends. Capital letters should work too.
"""

file =  input(" Enter the file type: ")
file = file.lower()
if  file.endswith(".py"):
    print("pyhton")
elif  file.endswith(".jpeg") or file.endswith("png") :
    print("IMAGE file")
elif file.endswith(".jpg"):
    print("jpg format file")
else:
    print("wrong FIle format")
