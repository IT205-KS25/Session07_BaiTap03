raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("  1. Hiển thị chuỗi dữ liệu gốc")
    print("  2. Chuẩn hóa dữ liệu và in báo cáo")
    print("  3. Tìm kiếm nhân viên theo mã ID")
    print("  4. Thoát chương trình")
    user_choose_str = input("Nhập lựa chọn của bạn: ")
    if not user_choose_str.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!\n")
        continue
    else:
        user_choose_int = int(user_choose_str)
        match user_choose_int:
            case 1:
                print("Dữ liệu gốc:" + raw_data)
            case 2:
                user_separate = raw_data.split("|")
                print("\n" + "-" * 62)
                print(f"{'MÃ NV':<10} {'HỌ VÀ TÊN':<20} {'SỐ ĐIỆN THOẠI':<18} {'PHÒNG BAN':<10}")
                print("-" * 62)
                for i in range(0,len(user_separate)):
                    parts = user_separate[i].split(";")
                
                    user_id = parts[0].strip().upper()
                    user_name = parts[1].strip().title()
                    user_depart = parts[3].strip().upper()
                    user_phone = parts[2].strip().replace("-", "") 
                    
                    if user_phone.isdigit():
                        user_phone_display = f"******{user_phone[6:]}"
                        
                    else:
                        user_phone_display = "Invalid Format"
                    
                    print(f"{user_id:<10} {user_name:<20} {user_phone_display:<18} {user_depart:<10}")
                print("-" * 62+"\n")
            case 3:
                search_user_id_input = input("Nhập Mã nhân viên cần tìm: ")
                validate_search_user_id_input = search_user_id_input.strip().upper()
                user_separate = raw_data.split("|")
                isFound = False

                for i in range(0,len(user_separate)):
                    parts = user_separate[i].split(";")
                
                    user_id = parts[0].strip().upper()
                    if user_id == validate_search_user_id_input:
                        user_name = parts[1].strip().title()
                        user_depart = parts[3].strip().upper()
                        user_phone = parts[2].strip().replace("-", "") 
                        
                        if user_phone.isdigit():
                            user_phone_display = f"******{user_phone[6:]}"
                            
                        else:
                            user_phone_display = "Invalid Format"

                        print("\nTìm thấy nhân viên!") 
                        print("-" * 62)
                        print(f"{'MÃ NV':<10} {'HỌ VÀ TÊN':<20} {'SỐ ĐIỆN THOẠI':<18} {'PHÒNG BAN':<10}")
                        print("-" * 62)
                        print(f"{user_id:<10} {user_name:<20} {user_phone_display:<18} {user_depart:<10}")
                        print("-" * 62+"\n")
                        isFound = True
                        break
                    else:
                        continue
                if isFound == False:
                    print("Không tìm thấy nhân viên")
            case 4:
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!\n")
                continue
            
            