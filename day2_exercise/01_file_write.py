logs = ["09:00 | user001 | เข้าสู่ระบบ", "09:05 | user002 | เข้าสู่ระบบ"]

# เขียนโค้ดเพื่อบันทึก logs ลงในไฟล์ชื่อ "access_logs.txt" โดยใช้โหมดเขียน (write mode)
with open("access_logs.txt", "w", encoding="utf-8") as f:
    for log in logs:
        f.write(log + "\n")

# เขียนต่อท้าย (append) logs ลงในไฟล์ชื่อ "access_logs.txt" โดยใช้โหมดต่อท้าย (append mode)
with open("access_logs.txt", "a", encoding="utf-8") as f:
    f.write("09:20 | user003 | ออกจากระบบ\n")