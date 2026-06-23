import qrcode

# 1. รับค่าจากผู้ใช้ผ่าน Terminal
user_data = input("กรุณากรอกข้อมูลที่ต้องการสร้าง QR Code: ")

# 2. นำค่าที่ผู้ใช้ป้อนไปสร้าง QR Code
img = qrcode.make(user_data)
type(img)  # qrcode.image.pil.PilImage

# 3. บันทึก QR Code เป็นไฟล์ PNG
img.save("qrcode.png")

print("QR Code ถูกสร้างและบันทึกเป็นไฟล์ qrcode.png เรียบร้อยแล้ว")