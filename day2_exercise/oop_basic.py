class Equipment:
    # สร้าง constructor
    def __init__(self, asset_id=None, name=None, status="พร้อมใช้งาน"):
        self.asset_id = asset_id
        self.name = name
        self.status = status
    
    # สร้าง Method สำรหับแสดงข้อมูลอุปกรณ์
    def report(self):
        return f"[{self.asset_id}] {self.name} - สถานะ {self.status}"
    
# สร้าง object ของอุปกรณ์
radio = Equipment("EQ001", "วิทยุสื่อสาร")

#แสดงข้อมูลอุปกรณ์
#print(radio.report())

radio2 = Equipment("EQ002", "กล้องถ่ายรูป", "ไม่พร้อมใช้งาน")
#print(radio2.report())

radio3 = Equipment()
#print(radio3.report())