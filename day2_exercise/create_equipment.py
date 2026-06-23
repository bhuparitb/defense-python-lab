from connection_pg import get_connection
from psycopg2.extras import RealDictCursor

def create_equipment(asset_id, name, status, quantity):
    # สร้างข้อมูลอุปกรณ์ใหม่ในฐานข้อมูล
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute("INSERT INTO equipment (asset_id, name, status, quantity) VALUES (%s, %s, %s, %s) RETURNING id", (asset_id, name, status, quantity))
        new_id = cursor.fetchone()['id']
        conn.commit()
        print(f"\nสร้างข้อมูลอุปกรณ์ใหม่สำเร็จ (รหัส: {new_id})")
        return new_id
    except Exception as e:
        print(f"เกิดข้อผิดพลาดในการสร้างข้อมูลอุปกรณ์: {e}")
        return None
    finally:
        if conn:
            conn.close()

# ทดสอบการสร้างข้อมูลอุปกรณ์
create_equipment("EQ-004", "กล้องวงจรปิด CCTV", "พร้อมใช้งาน", 10)
