def calculate_rate(op, total):
    return round(op / total * 100, 2) if total else 0

def classify(rate):
    if rate >= 90: return "พร้อมเต็มอัตรา"
    if rate >= 70: return "พร้อมปฏิบัติการ"
    return "ต้องปรับปรุง"

UNIT_THRESHOLD = 70