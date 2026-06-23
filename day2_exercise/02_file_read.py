# การอ่านไฟล์ใน python 3 วิธี
# 1. อ่านข้อมูลทั้งหมดในไฟล์
# f.read

with open("access_logs.txt", "r", encoding="utf-8") as f:
    content = f.read() # อ่านข้อมูลทั้งหมดในไฟล์
    print(content)

# 2. อ่านข้อมูลทีละบรรทัดในไฟล์
with open("access_logs.txt", "r", encoding="utf-8") as f:
    for line in f: # อ่านแต่ละบรรทัดในไฟล์
        print(line.strip())  # .strip() 

# 3. เก็บลง list ของแต่ละบรรทัดในไฟล์
with open("access_logs.txt", "r", encoding="utf-8") as f:
    lines = f.readlines() # เก็บลง list ของแต่ละบรรทัดในไฟล์
    print(lines)