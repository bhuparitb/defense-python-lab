import math
a = 50
b = 7

print("การใช้ตัวดำเนินการทางคณิตศาสตร์")
print(a + b)  # Addition
print(a - b)  # Subtraction
print(a * b)  # Multiplication
print(f"{(a / b):.5f}")  # Division
print(a // b) # Floor Division
print(a % b)  # Modulus
print(a ** 2, "\n") # Exponentiation

# ปัดเศษขึ้น
print("การปัดเศษขึ้น ปัดเศษลง และปัดเศษตามปกติ")
print(math.ceil(a / b))  # Output: 4 ปัดเศษขึ้น
print(math.floor(a / b)) # Output: 3 ปัดเศษลง
print(round(a / b), "\n")      # Output: 4 ปัดเศษตามปกติ

# การใช้ตัวดำเนินการเปรียบเทียบ
print("การใช้ตัวดำเนินการเปรียบเทียบ")
print(a > b)   # Greater than
print(a < b)   # Less than
print(a == b)  # Equal to
print(a != b)  # Not equal to
print(a >= b)  # Greater than or equal to
print(a <= b, "\n")  # Less than or equal to

# การใช้ตัวดำเนินการเชิงตรรกะ
print("การใช้ตัวดำเนินการเชิงตรรกะ")
print(a > 30 and b < 10)  # Logical AND
print(a > 30 or b < 5)    # Logical OR
print(not(a > 30), "\n")  # Logical NOT
