def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("⚠ หารด้วยศูนย์ไม่ได")
        return None
    except TypeError:
        print("⚠ ชนิดข้อมูลไม่ถูกต้อง")
        return None


result1 = safe_divide(10, 2)
print(result1)
result2 = safe_divide(10, 0)
print(result2)
result3 = safe_divide(10, "a")
print(result3)
