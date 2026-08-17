def check_age(age):
    if age < 0:
        # โยน ValueError พร้อมข้อความเตือน
        raise ValueError("อายุต้องไม่ติดลบ")
    return f"อายุของคุณคือ {age} ปี"

print(check_age(0))
# Output: ValueError: อายุต้องไม่ติดลบ (โปรแกรมจะหยุดทำงานทันที)