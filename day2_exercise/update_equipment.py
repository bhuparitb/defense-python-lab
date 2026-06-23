from connection_pg import get_connection
from psycopg2.extras import RealDictCursor

def update_equipment(id, asset_id=None, name=None, status=None, quantity=None):
    # อัพเดตข้อมูลอุปกรณ์ในฐานข้อมูลตามรหัสอุปกรณ์
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # สร้างคำสั่ง SQL สำหรับการอัปเดตข้อมูล
        update_fields = []
        update_values = []

        if asset_id is not None:
            update_fields.append("asset_id = %s")
            update_values.append(asset_id)
        if name is not None:
            update_fields.append("name = %s")
            update_values.append(name)
        if status is not None:
            update_fields.append("status = %s")
            update_values.append(status)
        if quantity is not None:
            update_fields.append("quantity = %s")
            update_values.append(quantity)
        
        if not update_fields:
            print("ไม่พบข้อมูลที่ต้องการอัปเดต")
            return
        
        update_values.append(id)
        sql = f"UPDATE equipment SET {', '.join(update_fields)} WHERE id = %s"

        cursor.execute(sql, tuple(update_values))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"\nอัปเดตข้อมูลอุปกรณ์สำเร็จ (รหัส: {id})")
            return True
        else:
            print(f"ไม่พบข้อมูลอุปกรณ์ที่มีรหัส: {id}")
            return False
    except Exception as e:
        print(f"เกิดข้อผิดพลาดในการอัปเดตข้อมูลอุปกรณ์: {e}")
        return
    finally:
        if conn:
            conn.close()


update_equipment(2, status="พร้อมใช้งาน", quantity=15)