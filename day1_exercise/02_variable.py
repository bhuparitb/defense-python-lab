# การสร้างตัวแปรในภาษา python
unit_name = "กองพันสื่อสาร"    # str
equiment_count = 48         # int
readiness = 92.5            # float
is_operational = True       # bool

# แสดงชนิดตัวแปร
print("Type of unit_name:", type(unit_name))
print("Unit name:", unit_name)

print("Type of equiment_count:", type(equiment_count))
print("Equipment count:", equiment_count)

print("Type of readiness:", type(readiness))
print("Readiness:", readiness)

print("Type of is_operational:", type(is_operational))
print("Is operational:", is_operational)

# ตัวอย่างแสดงผลข้อมูลแบบฟอร์แมต
print("ยินดีต้อนรับสู่", unit_name, "ของเรา")
print(f"ยินดีต้อนรับสู่ {unit_name} ของเรา")
print("ยินดีต้อนรับสู่ %s ของเรา %d, Operational %d" % (unit_name, equiment_count, is_operational))
print("ยินดีต้อนรับสู่ {} ของเรา".format(unit_name))