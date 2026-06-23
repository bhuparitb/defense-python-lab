from connection_pg import get_connection
from psycopg2.extras import RealDictCursor

def read_equipment_by_id(id):
    # อ่านข้อมูลอุปกรณ์จากฐานข้อมูล
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute("SELECT * FROM equipment WHERE id = %s", (id, ))
        equipment = cursor.fetchone()

        if equipment:
            print(f"\nข้อมูลอุปกรณ์ (รหัส: {id}):")
            print("-" * 50)
            print(f"รหัสอุปกรณ์: { equipment['asset_id']}, ชื่ออุปกรณ์: {equipment['name']}, สถาน: {equipment['status']}, จำนวน: {equipment['quantity']}")
            print("-" * 50)
        else:
            print(f"ไม่พบข้อมูลอุปกรณ์ที่มีรหัส: {id}")
        return equipment
    except Exception as e:
        print(f"เกิดข้อผิดพลาดในการอ่านข้อมูลอุปกรณ์: {e}")
        return []
    finally:
        if conn:
            conn.close()

# ทดสอบการอ่านข้อมูลอุปกรณ์
read_equipment_by_id(3)
