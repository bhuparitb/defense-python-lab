from connection_pg import get_connection
from psycopg2.extras import RealDictCursor

def delete_equipment(id):
    # ลบข้อมูลอุปกรณ์จากฐานข้อมูล
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        cursor.execute("DELETE FROM equipment WHERE id = %s", (id, ))
        conn.commit()

        if cursor.rowcount > 0:
            print(f"\nลบข้อมูลอุปกรณ์สำเร็จ (รหัส: {id})")
            return True
        else:
            print(f"ไม่พบข้อมูลอุปกรณ์ที่มีรหัส: {id}")
            return False
    except Exception as e:
        print(f"เกิดข้อผิดพลาดในการลบข้อมูลอุปกรณ์: {e}")
        return False
    finally:
        if conn:
            conn.close()

delete_equipment(4)