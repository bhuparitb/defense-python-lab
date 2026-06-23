# สร้าง function  หา factorial ของตัวเลข
def factorial(n):
    if n < 0:
        return "ไม่สามารถคำนวณ factorial ของตัวเลขติดลบได้"
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
# สร้างฟังก์ชันหาค่า Fibonacci ของตัวเลข
def fibonacci(n):
    if n < 0:
        return "ไม่สามารถคำนวณ Fibonacci ของตัวเลขติดลบได้"
    elif n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b