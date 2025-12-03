import csv
import os
import matplotlib.pyplot as plt

FILE_NAME = "data.csv"


def load_data():
    students = []

    if not os.path.exists(FILE_NAME):
        return students

    with open(FILE_NAME, mode="r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["diem_toan"] = float(row["diem_toan"])
            row["diem_ly"] = float(row["diem_ly"])
            row["diem_hoa"] = float(row["diem_hoa"])
            row["diem_tb"] = float(row["diem_tb"])
            students.append(row)

    return students


def save_data(students):
    with open(FILE_NAME, mode="w", encoding="utf-8", newline="") as f:
        fieldnames = ["id", "ten", "diem_toan", "diem_ly", "diem_hoa", "diem_tb", "xep_loai"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)


def tinh_tb(toan, ly, hoa):
    return round((toan + ly + hoa) / 3, 2)


def xep_loai(tb):
    if tb >= 8:
        return "Giỏi"
    elif tb >= 6.5:
        return "Khá"
    elif tb >= 5:
        return "Trung Bình"
    else:
        return "Yếu"


def hien_thi_danh_sach(students):
    print("\n===== DANH SÁCH SINH VIÊN =====")
    print(f"{'Mã SV':<10} {'Tên':<20} {'Toán':<6} {'Lý':<6} {'Hóa':<6} {'TB':<6} {'Xếp loại'}")
    print("-" * 70)
    for sv in students:
        print(f"{sv['id']:<10} {sv['ten']:<20} {sv['diem_toan']:<6} {sv['diem_ly']:<6} "
              f"{sv['diem_hoa']:<6} {sv['diem_tb']:<6} {sv['xep_loai']}")
    print()


def them_sinh_vien(students):
    print("\n=== THÊM SINH VIÊN ===")
    ma = input("Nhập mã SV: ").strip()
    if any(sv["id"] == ma for sv in students):
        print("⚠ Mã sinh viên đã tồn tại!")
        return

    ten = input("Nhập tên SV: ").strip()

    try:
        toan = float(input("Điểm Toán: "))
        ly = float(input("Điểm Lý: "))
        hoa = float(input("Điểm Hóa: "))
    except:
        print("⚠ Điểm phải là số!")
        return

    if not all(0 <= x <= 10 for x in [toan, ly, hoa]):
        print("⚠ Điểm phải trong khoảng 0–10!")
        return

    tb = tinh_tb(toan, ly, hoa)
    loai = xep_loai(tb)

    sv = {
        "id": ma,
        "ten": ten,
        "diem_toan": toan,
        "diem_ly": ly,
        "diem_hoa": hoa,
        "diem_tb": tb,
        "xep_loai": loai
    }

    students.append(sv)
    print("✔ Thêm sinh viên thành công!")


def cap_nhat_sinh_vien(students):
    print("\n=== CẬP NHẬT SINH VIÊN ===")
    ma = input("Nhập mã SV cần cập nhật: ")

    for sv in students:
        if sv["id"] == ma:
            print(f"Tìm thấy sinh viên: {sv['ten']}")
            try:
                toan = float(input("Điểm Toán mới: "))
                ly = float(input("Điểm Lý mới: "))
                hoa = float(input("Điểm Hóa mới: "))
            except:
                print("⚠ Điểm phải là số!")
                return

            if not all(0 <= x <= 10 for x in [toan, ly, hoa]):
                print("⚠ Điểm phải trong khoảng 0–10!")
                return

            sv["diem_toan"] = toan
            sv["diem_ly"] = ly
            sv["diem_hoa"] = hoa
            sv["diem_tb"] = tinh_tb(toan, ly, hoa)
            sv["xep_loai"] = xep_loai(sv["diem_tb"])

            print("✔ Cập nhật thành công!")
            return

    print("⚠ Không tìm thấy sinh viên!")


def xoa_sinh_vien(students):
    print("\n=== XOÁ SINH VIÊN ===")
    ma = input("Nhập mã SV cần xoá: ")

    for sv in students:
        if sv["id"] == ma:
            confirm = input("Bạn có chắc muốn xoá? (y/n): ")
            if confirm.lower() == "y":
                students.remove(sv)
                print("✔ Đã xoá thành công!")
            return

    print("⚠ Không tìm thấy sinh viên!")


def tim_kiem(students):
    print("\n=== TÌM KIẾM ===")
    keyword = input("Nhập tên hoặc mã SV cần tìm: ").lower()

    results = [sv for sv in students if keyword in sv["id"].lower() or keyword in sv["ten"].lower()]

    if results:
        hien_thi_danh_sach(results)
    else:
        print("⚠ Không tìm thấy sinh viên nào!")


def sap_xep(students):
    print("\n1. Sắp xếp theo điểm TB giảm dần")
    print("2. Sắp xếp theo tên A-Z")
    choice = input("Chọn: ")

    match choice:
        case "1":
            students.sort(key=lambda x: x["diem_tb"], reverse=True)
        case "2":
            students.sort(key=lambda x: x["ten"])
        case _:
            print("⚠ Lựa chọn không hợp lệ!")
            return

    print("✔ Sắp xếp thành công!")


def thong_ke(students):
    print("\n=== THỐNG KÊ XẾP LOẠI ===")
    cnt = {"Giỏi": 0, "Khá": 0, "Trung Bình": 0, "Yếu": 0}

    for sv in students:
        cnt[sv["xep_loai"]] += 1

    for loai, so_luong in cnt.items():
        print(f"{loai}: {so_luong}")

    return cnt


def ve_bieu_do(students):
    print("\n=== VẼ BIỂU ĐỒ ===")
    cnt = thong_ke(students)

    labels = list(cnt.keys())
    values = list(cnt.values())

    print("1. Biểu đồ tròn")
    print("2. Biểu đồ cột")
    choice = input("Chọn kiểu biểu đồ: ")

    match choice:
        case "1":
            plt.pie(values, labels=labels, autopct="%1.1f%%")
            plt.title("Tỉ lệ xếp loại sinh viên")
            plt.show()
        case "2":
            plt.bar(labels, values, color="skyblue")
            plt.xlabel("Xếp loại")
            plt.ylabel("Số lượng")
            plt.title("Thống kê xếp loại sinh viên")
            plt.show()
        case _:
            print("⚠ Lựa chọn không hợp lệ!")


def menu():
    students = load_data()

    while True:
        print("\n======== MENU QUẢN LÝ SINH VIÊN ========")
        print("1. Hiển thị danh sách sinh viên")
        print("2. Thêm mới sinh viên")
        print("3. Cập nhật thông tin sinh viên")
        print("4. Xoá sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Sắp xếp danh sách")
        print("7. Thống kê điểm TB")
        print("8. Vẽ biểu đồ thống kê")
        print("9. Lưu vào file CSV")
        print("10. Thoát")
        ch = input("Chọn chức năng: ")

        match ch:
            case "1": hien_thi_danh_sach(students)
            case "2": them_sinh_vien(students)
            case "3": cap_nhat_sinh_vien(students)
            case "4": xoa_sinh_vien(students)
            case "5": tim_kiem(students)
            case "6": sap_xep(students)
            case "7": thong_ke(students)
            case "8": ve_bieu_do(students)
            case "9":
                save_data(students)
                print("✔ Đã lưu vào file CSV!")
            case "10":
                save_data(students)
                print("✔ Đã lưu dữ liệu & thoát chương trình.")
                break
            case _:
                print("⚠ Lựa chọn không hợp lệ!")


# ========================= RUN ============================
menu()
