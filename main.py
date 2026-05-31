raw_input = "   nGuyen vaN aN  ;  2004   "
list_info = raw_input.split(";")
current_year = 2026
while True:
    print('''
===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
1. Hiển thị chuỗi dữ liệu gốc
2. Chuẩn hóa Họ tên và tính Tuổi
3. Tạo Mã ID và Email tự động
4. Thoát chương trình
=====================================
    ''')
    choice = int(input("Nhập lựa chọn của bạn (1-4): "))

    match choice:
        case 1:
            print(raw_input)
        case 2:

            info_name = list_info[0].strip().title()
            info_year = int(list_info[1].strip())
            list_item_name = info_name.split(" ")
            
            current_age = current_year - info_year
            print("[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:")
            print(f"- Họ và tên: {info_name}")
            print(f"- Tuổi hiện tại: {current_age}")
        case 3:
            info_name = list_info[0].strip().title()
            list_item_name = info_name.split(" ")
            last_name = list_item_name[0]
            middle_name = list_item_name[1]
            first_name = list_item_name[2]
            info_year = list_info[1].strip()

            email = (last_name[0] + middle_name[0] + first_name[0] + "@company.com").strip().replace(" ","").lower()
            id = (first_name[0:2:1] + info_year[2:4:]).upper()
            print("=======================================")
            print(f"{"THẺ THÀNH VIÊN":^38}")
            print("=======================================")
            print(f"{"Họ và tên:":<15}: {info_name:<20}")
            print(f"{"Mã ID:":<15}: {id:<20}")
            print(f"{"Email:":<15}: {email:<20}")
            print(f"=======================================")
        case 4:
            print("Chương trình đã dừng")
            break
        case _: 
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
