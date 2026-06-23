# เขียน unit_summary(name, *scores) รับชือ
# หน่วยและค่าความพร้อมหลายค่า คืนข้อความสรุปค่าเฉลียและจํานวนครังทีวั

def unit_summary(name, *scores):
    if not scores:
        return f"{name}: ยังไม่มีข้อมูล"
    avg = sum(scores) / len(scores)
    return f"{name}: เฉลี่ย {avg:.2f}% จาก {len(scores)} ครั้ง"

# เรียกใช้ function unit_summary()
print(unit_summary("กองพันสื่อสาร",  90, 85, 95))
print(unit_summary("กองพันทหารราบ", 70, 75, 80, 65))
print(unit_summary("กองพันทหารปืนใหญ่"))