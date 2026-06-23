# การ import มาทั้ง module
import day1_exercise.readiness_utils as readiness_utils

print(readiness_utils.calculate_rate(44, 40)) #110.0
print(readiness_utils.classify(95)) #พร้อมเต็มอัตรา
print(readiness_utils.classify(75)) #พร้อมปฏิบัติการ
print(readiness_utils.classify(50)) #ต้องปรับปรุง
print(readiness_utils.UNIT_THRESHOLD) #70
print("---------------------")

# การ import เฉพาะ function/class ที่ต้องการ
from day1_exercise.readiness_utils import calculate_rate
print(calculate_rate(44, 40)) #110.0
print("---------------------")

# การ import เฉพาะฟังก์ชันที่ต้องการและตั้งชื่อใหม่
from day1_exercise.readiness_utils import classify as cf, UNIT_THRESHOLD as uth
print(cf(95)) #พร้อมเต็มอัตรา
print(cf(75)) #พร้อมปฏิบัติการ
print(cf(50)) #ต้องปรับปรุง
print(uth) #70