import re #re stands for Regular Expression.- It is a Python module used to search and check patterns in strings.
#We use it to validate email addresses. 
email=input("enter your emsil :")
pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a.zA-Z]{2,}$'

if re.match(pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")