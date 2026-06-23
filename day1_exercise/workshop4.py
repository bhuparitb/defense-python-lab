# โจทย์: functio evluate_unit รับข้อมูลหน่วย คำนวณเปอร์เซ็นต์ และคืนข้อความสรุปสถานะการพร้อมของหน่วย
def evaluate_unit(name, op, total):
    rate = round(op / total * 100, 1) if total else 0
    if rate >= 90:
        status = "พร้อมเต็มอัตรา"
    elif rate >= 70:
        status = "พร้อมปฏิบัติการ"
    else:
        status = "ต้องปรับปรุง"
    return f"{name}: {op}/{total} ({rate}%) -> {status}"

print(evaluate_unit("กองพันสื่อสารที่ 1", 45, 48))
print(evaluate_unit("ศูนย์ไซเบอร์", 18, 18))