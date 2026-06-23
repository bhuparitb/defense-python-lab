# สร้างตัวแปรแบบ dictionary
units = {
    "กองพันสื่อสารที่ 1": 95,
    "กองพันสื่อสารที่ 2": 68,
    "ศูนย์ไซเบอร์": 88,
    "ฝ่ายดาวเทียม": 45,
}

print(units["ฝ่ายดาวเทียม"])  # แสดงค่าของ key "กองพันสื่อสารที่ 1"

ready_count = 0
for name, score in units.items():
    if score >= 70:
        status = "พร้อม ✅"
        ready_count += 1
    else:
        status = "ไม่พร้อม ❌"
    print(f"{name:<20} \t\t{score:>3}% {status}")

print('-' * 40)
print(f"พร้อม {ready_count} จาก {len(units)} หน่วย")