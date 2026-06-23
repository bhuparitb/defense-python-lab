class Equipment:
    # สร้าง constructor
    def __init__(self, asset_id=None, name=None, status="พร้อมใช้งาน"):
        self.asset_id = asset_id
        self.name = name
        self.status = status
    
    # สร้าง Method สำรหับแสดงข้อมูลอุปกรณ์
    def report(self):
        return f"[{self.asset_id}] {self.name} - สถานะ {self.status}"
    
