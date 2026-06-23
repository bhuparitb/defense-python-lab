import os

f = "access_logs.txt"

# ตรวจว่าไฟล์มีอยู่ก่อนทำงานเสมอ
if os.path.exists(f):
    print(f"ไฟล์ {f} ถูกสร้างไว้แล้ว")
    # อ่านขนาดของไฟล์
    size = os.path.getsize(f)
    print(f"ขนาดของไฟล์คือ {size} bytes")
    # คำสั่งลบไฟล์
    os.remove(f)
    print(f"ไฟล์ {f} ถูกลบเรียบร้อยแล้ว")
else:
    print(f"ไฟล์ {f} ไม่มีไฟล์")