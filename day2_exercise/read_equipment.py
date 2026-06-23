from connection_pg import get_connection
from psycopg2.extras import RealDictCursor

def read_equipment():
    # อ่านข้อมูลอุปกรณ์จากฐานข้อมูล
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute("SELECT * FROM equipment")
        equipment_list = cursor.fetchall()

        print(f"\nข้อมูลอุปกรณ์ทั้งหมด ({len(equipment_list)} รายการ):")
        print("-" * 50)

        for equipment in equipment_list:
            print(f"รหัสอุปกรณ์: {equipment['asset_id']}, ชื่ออุปกรณ์: {equipment['name']}, สถานะ: {equipment['status']}, จำนวน: {equipment['quantity']}")
        return equipment_list
    except Exception as e:
        print(f"เกิดข้อผิดพลาดในการอ่านข้อมูลอุปกรณ์: {e}")
        return []
    finally:
        if conn:
            conn.close()

# ทดสอบการอ่านข้อมูลอุปกรณ์
result = read_equipment()
