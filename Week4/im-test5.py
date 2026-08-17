students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78}
]

for student in students:
    print(student["name"], student["grade"])

# ผลลัพธ์:
# Alice 85
# Bob 92
# Charlie 78

# ปริ้นท์แยกเฉพาะรายชื่อ
names = [student["name"] for student in students]
print(names) # ได้ผลลัพธ์: ['Alice', 'Bob', 'Charlie']

# ปริ้นท์แยกเฉพาะเกรด
grades = [student["grade"] for student in students]
print(grades) # ได้ผลลัพธ์: [85, 92, 78]


student1, student2, student3 = students

print(student1) # ได้ผลลัพธ์: {'name': 'Alice', 'grade': 85}
print(student2["name"]) # ได้ผลลัพธ์: Bob