import time

units = ["กองพันสื่อสาร", "กองพันทหารราบ", "กองพันทหารปืนใหญ่", "กองพันทหารช่าง", "กองพันทหารสื่อสาร", "กองพันทหารราบพิเศษ"]

print(units[0])
print(units[3])
print('============')
print(units[-1])
print(units[0:3])  # แสดงรายการตั้งแต่ index 0 ถึง index 2
print('============')

for unit in units:
    print(unit)
print('============')

for index, unit in enumerate(units):
    print(f"หน่วยที่ {index+1}: {unit}")
print('============')

for i in range(1, 10):
    print(i)

print('============')

countdown = 10
while countdown > 0:
    print(f"นับถอยหลัง: {countdown}")
    countdown -= 1 # ลดค่าตัวแปร countdown ลง 1
    time.sleep(0.5)  # หยุดการทำงานของโปรแกรม 1 วินาที
print("นับถอยหลังเสร็จสิ้น!")