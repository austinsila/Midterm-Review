student = {
    "name": "John Doe",
    "age": 20,
    "major": "Computer Science",
    "GPA": 3.8,
    "courses": ["Data Structures", "Algorithms", "Databases"]
}
student["name"] = "Austin"
print(student["name"])
# del student["courses"]
# print(student)

a = student.pop("GPA")
print(a)
print(student)

student["courses"].remove("Data Structures")
print(student["courses"])

u = student.get("age")
print(u)
print(student.get("bobux"))
#get
#keys
#values
#update
#update
print(student.keys())
print(student.values())