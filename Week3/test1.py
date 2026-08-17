# score = 80
# result = "Pass" if score >= 60 else "Fail"
# print(result)


scores = [45, 80, 55, 30, 95]

# ใช้ Short-Hand If-Else วนลูปจัดการข้อมูลทีละตัว
results = ["Pass" if s >= 50 else "Fail" for s in scores]

print(results) 
# Output: ['Fail', 'Pass', 'Pass', 'Fail', 'Pass']


