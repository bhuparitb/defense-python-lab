from connection_pg import get_connection
from psycopg2.extras import RealDictCursor

# เพิ่มอุปกรณ์ใหม่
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

# อ่านข้อมูลอุปกรณ์ทั้งหมด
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

# อ่านข้อมูลอุปกรณ์จากฐานข้อมูล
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


# แกไ้ขอุปกรณ์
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

# ลบอุปกรณ์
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