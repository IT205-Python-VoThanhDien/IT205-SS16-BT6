# --- CHỨC NĂNG 1: XEM DANH SÁCH ---
def display_inventory(inventory):
    # Kiểm tra kho máu rỗng
    if len(inventory) == 0:
        print("\nKho máu hiện chưa có túi máu nào.")
        return

    print("\n--- DANH SÁCH KHO MÁU ---")
    # Sử dụng f-string định dạng căn lề ( < giúp căn trái)
    print(f"{'Mã Túi':<6} | {'Người Hiến':<16} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | Ngày Hết Hạn")
    print("-" * 62)

    total_volume = 0
    for bag in inventory:
        # Cắt chuỗi bằng dấu '-'
        info = bag.split('-')
        
        # Bóc tách từng phần tử từ list vừa cắt
        ma_tui = info[0]
        nguoi_hien = info[1]
        nhom_mau = info[2]
        the_tich = int(info[3]) # Ép kiểu để tính toán
        ngay_het_han = info[4]

        # Cộng dồn thể tích
        total_volume += the_tich
        
        # In thông tin túi máu ra bảng
        print(f"{ma_tui:<6} | {nguoi_hien:<16} | {nhom_mau:<8} | {the_tich} ml{' ':<4} | {ngay_het_han}")

    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


# --- HÀM MAIN: ĐIỀU HƯỚNG MENU ---
def main():
    # Dữ liệu mẫu (Mock Data) như đề bài yêu cầu
    blood_inventory = [
        "BL001-Nguyen Van A-O+-250-31/12/2026",
        "BL002-Tran Thi B-A--350-15/11/2026",
        "BL003-Le Van C-AB+-250-20/10/2026"
    ]

    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == '1':
            display_inventory(blood_inventory)
        elif choice == '2':
            print("Chức năng 2 đang phát triển...")
            # add_blood_bag(blood_inventory)
        elif choice == '3':
            print("Chức năng 3 đang phát triển...")
            # update_expiry(blood_inventory)
        elif choice == '4':
            print("Chức năng 4 đang phát triển...")
            # remove_blood_bag(blood_inventory)
        elif choice == '5':
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

# Lệnh này để đảm bảo hàm main() tự động chạy khi khởi động chương trình
if __name__ == "__main__":
    main()