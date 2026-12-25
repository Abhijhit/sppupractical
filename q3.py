student = {
    "name": "Abhijit",
    "age": 21,
    "city": "Pune"
}

print("Dictionary:", student)

print("Items:", student.items())

print("Keys:", student.keys())

student.pop("age")
print("After pop():", student)

student.popitem()
print("After popitem():", student)