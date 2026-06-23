import sys

def analyze_file(filename):
    total = 0
    comments = 0
    blanks = 0

    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            total += 1
            stripped = line.strip()
            if stripped == "":
                blanks += 1
            elif stripped.startswith("#"):
                comments += 1
    
    print(f"ไฟล์:\t{filename}")
    print(f"บรรทัดทั้งหมด:\t{total}")
    print(f"บรรทัดคอมเมนต์:\t{comments}")
    print(f"บรรทัดว่าง:\t{blanks}")
    print(f"บรรทัดโค้ด: {total-comments-blanks}")

if len(sys.argv) < 2:
    print("วิธีใช้: uv run hw01_1.py <ชื่อไฟล์.py>")
else:
    analyze_file(sys.argv[1])