# การสร้าง function ในภาษา python

def gret():
    print("ยินดีต้อนรับสู่ระบบของเรา!")


gret()  # เรียกใช้งาน function gret
print("============")

# function แบบมีรับ parameter
def report_status(name, score):
    print(f"หน่วย {name} มี readiness score: {score}")


report_status("กองพันสื่อสาร", 95.0)  # เรียกใช้งาน function report_status
report_status("กองพันทหารราบ", 68)  # เรียกใช้งาน function report_status
print("============")


# function แบบ parameter มีค่า default
def register(name, quantity=1):
    print(f"ลงทะเบียนหน่วย {name} จำนวน {quantity} คน")


register("กองพันสื่อสาร")  # เรียกใช้งาน function register
register("กองพันทหารราบ", 5)  # เรียกใช้งาน function register
print("============")

# function แบบมี return value
def calculate_readiness(score):
    if score >= 90:
        return "ยอดเยี่ยม"
    elif score >= 70:
        return "ดี"
    else:
        return "ต้องปรับปรุง"


# เรียกใช้งาน function calculate_readiness และแสดงผลลัพธ์
print(calculate_readiness(95))  # แสดงผล "ยอดเยี่ยม"
print(calculate_readiness(75))  # แสดงผล "ดี"
print("============")

# function รับ argv ไม่จำกัดจำนวน
def sum_score(*scores):
    total = sum(scores)
    print(f"ผลรวมของคะแนน: {total}")

sum_score(95, 88, 76)  # แสดงผลรวมของคะแนน