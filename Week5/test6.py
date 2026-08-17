def divide(a, b):
    if b == 0:
        raise ValueError("ห้ามเอา 0 มาหาร!") # 1. สั่งฟ้อง Error เองทันที

try:
    result = divide(10, 2)                  # 2. ลองรันดู (ซึ่งจะเจอ raise)
except ValueError as e:
    print(f"จับ Errorได้: {e}")             # 3. สลับมาทำตรงนี้ โปรแกรมเลยไม่ดับ