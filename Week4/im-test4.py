students = [
    {"name": "Alice", "grade": 85},
    {"name": "Bob", "grade": 92},
    {"name": "Charlie", "grade": 78}
]

# สั่งเรียงโดยดึงเฉพาะค่า ob["grade"] มาเป็นตัวเปรียบเทียบ
sorted_students = sorted(students, key=lambda ob: ob["grade"], reverse=True)

print(sorted_students)


a = sorted_students = sorted(students, key=lambda x: x["name"])
print(a)