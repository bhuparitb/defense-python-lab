import qrcode
from datetime import datetime

with open("data_qrcode.txt", "r", encoding="utf-8") as file:
    for line in file:
        user_data = line.strip()
        if user_data:
            img = qrcode.make(user_data)
            type(img)
            timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
            safe_name = "".join(c if c.isalnum() or c in "-_." else "_" for c in user_data)
            filename = f"qrcode_output/qrcode_{safe_name}_{timestamp}.png"
            img.save(filename)
            print(f"QR Code สำหรับ '{user_data}' ถูกสร้างและบันทึกเป็นไฟล์ {filename} เรียบร้อยแล้ว")