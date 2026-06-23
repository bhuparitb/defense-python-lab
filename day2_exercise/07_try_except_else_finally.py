# ตัวอย่างการเปิดอ่านไฟล์และจัดการข้อผิดพลาดด้วย try, except, else และ finally

def read_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read();
    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return None
    except IOError:
        print(f"Error: An I/O error '{file_path}'.")
        return None
    else:
        print("File read successfully.")
        return content
    finally:
        print("End of read file function.")

file_path = "access_logs.txt"
file_content = read_file(file_path)

if file_content is not None:
    print("File content:")
    print(file_content)