# Dataset orders:
orders:list[dict[str, str|int]] = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]


def Bai01():
    total_revune = 0
    is_suspicious = False 
    max_item = orders[0]
    min_item = orders[0]
    count_order_over_15 = 0
    the_supicious_item:list[dict[str, str|int]] = []
    for item in orders:
        if int(item["price"]) > int(max_item["price"]):
            max_item = item
        if int(item["price"]) < int(min_item["price"]):
            min_item = item
        if int(item["price"]) >= 15_000_000:
            count_order_over_15+=1
        if int(item["price"]) >= 50_000_000:
            the_supicious_item.append(item)
            is_suspicious = True 
        total_revune += int(item["price"])

    result = "Không có sản phẩm nào >  50 Triệu" if len(the_supicious_item) == 0 else the_supicious_item

    print(
        f"Tong doanh thu: {total_revune:,} VND \n"
        f"So don hang VIP (>= 15Tr): {count_order_over_15} don \n"
        f"Don hang gia tri CAO NHAT: {max_item["id"]} - {max_item["name"]} - ({max_item["price"]}) \n"
        f"Don hang gia tri THAP NHAT: {min_item["id"]} - {min_item["name"]} - ({min_item["price"]})"
    )
    print(f"CANH CAO RUI RO:")
    if isinstance(result, str):
        print(result)
    else:
        for item in result:
            print(f"Phát hiện don {item["id"]} có gia tri {item["price"]} > 50Tr !")
    print(f"KET LUAN CAM CO: Co is_suspicious = {is_suspicious}\n")

# Bai02
student_data = [
    {"id": "SV01", "name":  "  Nguyen Van An",  "Email": "an.nguyen@rikkei.edu.vn",  "SDT": "0987654321"},
    {"id": "SV02", "name":  "Tran Thi Bich ",   "Email": "bich_gmail.com",  "SDT": "0912345678"},
    {"id": "SV03", "name":  "Le Hoang Cuong ",  "Email": "cuong@gmail.com",  "SDT": "09876abcde"},
    {"id": "SV04", "name":  "  Pham Minh Dung ",  "Email": "dung@gmail.com",  "SDT": "0355667788"}
]

def Bai02():
    for student in student_data:
        reason = ""
        student.update(
            {
                "name": student["name"].strip(),
                "Email": student["Email"].strip(),
                "SDT": student["SDT"].strip() 
            }
        )
        if ("@" in student["Email"]) and (student["Email"].endswith(".com") or student["Email"].endswith(".edu.vn")) and (student["Email"].count("@") == 1) and(student["SDT"].isdigit()) and(student["SDT"].startswith("0")) and (len(student["SDT"]) == 10):
            result = "HO SO HOP LE "
        else:
            result = "KHONG HOP LE "
            if ("@" not in student["Email"]):
                reason += "(Thieu @) ! "
            if (student["Email"].count("@") > 1):
                reason += "(Email co nhieu hon 1 @ ! )"
            if not (student["Email"].endswith(".com") or student["Email"].endswith(".edu.vn")):
                reason += "(Email khong hop le) !"
            if not student["SDT"].isdigit():
                reason += "(SDT chua chu) ! "
            if len(student["SDT"]) != 10:
                reason += "(SDT chưa đủ số lượng) ! "
            if not student["SDT"].startswith("0"):
                reason += "(SDT Bat dau bang chu 0) ! "
        print(f"[{student["id"]}] {student['name']} | Email: {student['Email']} | SDT: {student['SDT']} -> {result  + reason}")

if __name__ == "__main__":
    print("Bài 01")
    Bai01()
    print("Bài 02")
    Bai02()