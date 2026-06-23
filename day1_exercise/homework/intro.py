# สร้างโปรเจกต์ ใหม่ เพิม package rich แล้วเขียน
# demo_rich.py ทีใช้ rich แสดงตารางรายชือ
# หน่วย 3 หน่วยพร้อมค่าความพร้อม
import sys
from datetime import date

print("ชื่อระบบ:\tระบบตรวจสอบความพร้อมในการปฏิบัติการ")
print("หน่วยงาน:\t\tกองเทคโนโลยีสารสนเทศ")
print(f"Python เวอร์ชัน:\t{sys.version.split()[0]}")
print(f"วันที่:\t\t{date.today()}")