# Python OOP: Public, Private, Protected และ Static
# Pubic - self.name เข้าถึงได้จากทุกที่
# Protected - self._name เข้าถึงได้จากคลาสภายในและคลาสที่สืบทอด
# Private - self.__name เข้าถึงได้เฉพาะภายในคลาสเท่านั้น
# static - @staticmethod ใช้สำหรับฟังก์ชันที่ไม่ต้องการเข้าถึงข้อมูลของคลาสหรืออินสแตนซ์

class BankAccount:
    # ----- class variable (shared ทุก instance) -------
    bank_name = "IT Genius Bank"    # public clas variable
    _interest_rate = 0.03           # protected class variable
    __total_accounts = 0            # private class variable
    
    # --- constractor ---
    def __init__(self, owner: str, balance: float):
        # Public --  เข้าถึงได้จากทุกที
        self.owner = owner

        # Protected - ขีดเดียว = "ขอร้อง" ว่าอย่าใช้นอก class
        self._balance = balance

        # private - สองขีด = name mangling จะกลายเป็น _Bankaccount__pin
        self.__pin = "0000"

# สร้าง object ของ BankAccount
acc1 = BankAccount("John Doe", 1000)
print("ชื่อเข้าของบัญชี:", acc1.owner) #เข้าถึง public
print("ยอดเงินในบัญชี:", acc1._balance) # เข้าถึง protected (ไม่แนะนำ)
#print("PIN:", acc1.__pin) # จะเกิดข้อผิดพลาด เพราะ __pin เป็น private
print(acc1._interest_rate)

print(acc1.__total_accounts)
