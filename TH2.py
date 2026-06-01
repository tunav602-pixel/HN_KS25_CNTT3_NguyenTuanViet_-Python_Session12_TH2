# Dữ liệu mẫu ban đầu hệ thống cung cấp
saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    try:
        choice = int(input('''
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
Mời bạn nhập lựa chọn (1-7): '''))
        
        if choice < 1 or choice > 7:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
            continue # Quay lại menu ngay lập tức

        match choice:
            case 1:
                #  Chức năng 1: Xem danh sách sổ tiết kiệm 
                if not saving_accounts:
                    print("Danh sách sổ tiết kiệm hiện đang trống")
                else:
                    print("\nDanh sách sổ tiết kiệm:")
                    for idx, acc in enumerate(saving_accounts, 1):
                        print(f"{idx}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
                              f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
                              f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")

            case 2:
                #  Chức năng 2: Mở sổ tiết kiệm mới 
                print("\n--- MỞ SỔ TIẾT KIỆM MỚI ---")
                
                # Bẫy 1 & 2: Validate Mã sổ và Tên khách hàng
                acc_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
                list_ids = [acc['account_id'] for acc in saving_accounts]
                if acc_id in list_ids:
                    print("Mã sổ tiết kiệm đã tồn tại!")
                    continue
                
                cus_name = input("Nhập tên khách hàng: ").strip().title()
                if not cus_name:
                    print("Tên khách hàng không được để trống!")
                    continue

                # Bẫy 3: Validate Số tiền gửi
                while True:
                    try:
                        balance = int(input("Nhập số tiền gửi: "))
                        if balance <= 0:
                            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                        else:
                            break
                    except ValueError:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                # Bẫy 3: Validate Kỳ hạn gửi
                while True:
                    try:
                        term_months = int(input("Nhập kỳ hạn gửi theo tháng: "))
                        if term_months <= 0:
                            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                        else:
                            break
                    except ValueError:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                # Bẫy 4: Validate Lãi suất
                while True:
                    try:
                        interest_rate = float(input("Nhập lãi suất năm (%): "))
                        if interest_rate <= 0:
                            print("Lãi suất không hợp lệ!")
                        else:
                            break
                    except ValueError:
                        print("Lãi suất không hợp lệ!")

                # Thêm sổ mới hợp lệ vào hệ thống
                saving_accounts.append({
                    "account_id": acc_id,
                    "customer_name": cus_name,
                    "balance": balance,
                    "term_months": term_months,
                    "interest_rate": interest_rate,
                    "status": "active"
                })
                print(f"Mở sổ tiết kiệm {acc_id} thành công!")

            case 3:
                # Chức năng 3: Cập nhật thông tin sổ tiết kiệm 
                print("\n--- CẬP NHẬT THÔNG TIN SỔ TIẾT KIỆM ---")
                acc_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
                
                list_ids = [acc['account_id'] for acc in saving_accounts]
                if acc_id not in list_ids:
                    print("Không tìm thấy mã sổ tiết kiệm")
                    continue
                
                # Định vị index của tài khoản trong danh sách
                idx = list_ids.index(acc_id)
                
                # Bẫy 6: Thao tác trên sổ đã tất toán
                if saving_accounts[idx]['status'] == 'closed':
                    print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                    continue

                # Nhập thông tin mới kèm kiểm tra tính hợp lệ
                new_name = input("Nhập tên khách hàng mới: ").strip().title()
                if not new_name:
                    print("Tên khách hàng không được để trống")
                    continue

                while True:
                    try:
                        new_balance = int(input("Nhập số tiền gửi mới: "))
                        if new_balance <= 0:
                            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                        else:
                            break
                    except ValueError:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                while True:
                    try:
                        new_term = int(input("Nhập kỳ hạn mới theo tháng: "))
                        if new_term <= 0:
                            print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                        else:
                            break
                    except ValueError:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ")

                while True:
                    try:
                        new_rate = float(input("Nhập lãi suất năm mới (%): "))
                        if new_rate <= 0:
                            print("Lãi suất không hợp lệ!")
                        else:
                            break
                    except ValueError:
                        print("Lãi suất không hợp lệ!")

                # Tiến hành cập nhật dữ liệu
                saving_accounts[idx]['customer_name'] = new_name
                saving_accounts[idx]['balance'] = new_balance
                saving_accounts[idx]['term_months'] = new_term
                saving_accounts[idx]['interest_rate'] = new_rate
                print(f"Cập nhật thành công thông tin sổ {acc_id}!")

            case 4:
                # Chức năng 4: Tất toán sổ tiết kiệm 
                print("\n--- TẤT TOÁN SỔ TIẾT KIỆM ---")
                acc_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
                
                list_ids = [acc['account_id'] for acc in saving_accounts]
                if acc_id not in list_ids:
                    print("Không tìm thấy mã sổ tiết kiệm")
                    continue
                
                idx = list_ids.index(acc_id)
                if saving_accounts[idx]['status'] == 'closed':
                    print("Sổ tiết kiệm này đã được tất toán từ trước!")
                else:
                    saving_accounts[idx]['status'] = 'closed'
                    print(f"Đã tất toán sổ tiết kiệm {acc_id} thành công! Trạng thái chuyển sang 'closed'.")

            case 5:
                #  Chức năng 5: Tính lãi dự kiến khi đến hạn 
                print("\n--- TÍNH LÃI DỰ KIẾN KHI ĐẾN HẠN ---")
                acc_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
                
                list_ids = [acc['account_id'] for acc in saving_accounts]
                if acc_id not in list_ids:
                    print("Không tìm thấy mã sổ tiết kiệm")
                    continue
                
                idx = list_ids.index(acc_id)
                if saving_accounts[idx]['status'] == 'closed':
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    continue

                # Lấy thông tin tính lãi
                acc = saving_accounts[idx]
                interest = acc['balance'] * acc['interest_rate'] / 100 * acc['term_months'] / 12
                total_receive = acc['balance'] + interest
                
                print(f"Sổ tiết kiệm: {acc['account_id']} - Chủ sở hữu: {acc['customer_name']}")
                print(f"+ Tiền gốc ban đầu: {acc['balance']} VND")
                print(f"+ Tiền lãi dự kiến khi đến hạn: {interest:.2f} VND")
                print(f"+ Tổng tiền nhận khi đến hạn: {total_receive:.2f} VND")

            case 6:
                # *** Chức năng 6: Kiểm tra điều kiện rút trước hạn ***
                print("\n--- KIỂM TRA ĐIỀU KIỆN RÚT TRƯỚC HẠN ---")
                acc_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
                
                list_ids = [acc['account_id'] for acc in saving_accounts]
                if acc_id not in list_ids:
                    print("Không tìm thấy mã sổ tiết kiệm")
                    continue
                
                idx = list_ids.index(acc_id)
                if saving_accounts[idx]['status'] == 'closed':
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    continue

                # Bẫy 7: Validate số tháng thực gửi
                while True:
                    try:
                        months_spent = int(input("Nhập số tháng thực gửi: "))
                        if months_spent <= 0:
                            print("Số tháng thực gửi không hợp lệ!")
                        else:
                            break
                    except ValueError:
                        print("Số tháng thực gửi không hợp lệ!")

                acc = saving_accounts[idx]
                # Xác định lãi suất áp dụng tùy vào số tháng thực gửi
                if months_spent < acc['term_months']:
                    print("-> Kết quả kiểm tra: Khách hàng rút TRƯỚC HẠN. Áp dụng lãi suất cố định 0.5%/năm.")
                    applied_rate = 0.5
                else:
                    print("-> Kết quả kiểm tra: Khách hàng rút ĐÚNG HẠN/SẮP ĐẾN HẠN. Hưởng lãi suất ban đầu.")
                    applied_rate = acc['interest_rate']

                # Tính lãi thực tế theo lãi suất áp dụng
                actual_interest = acc['balance'] * applied_rate / 100 * months_spent / 12
                actual_total = acc['balance'] + actual_interest

                print(f"+ Lãi suất áp dụng thực tế: {applied_rate}%/năm")
                print(f"+ Tiền lãi thực nhận: {actual_interest:.2f} VND")
                print(f"+ Tổng tiền thực nhận (Gốc + Lãi): {actual_total:.2f} VND")

            case 7:
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý TechBank. Tạm biệt!")
                break
                
    except ValueError:
        # Bẫy 8: Xử lý khi người dùng nhập chuỗi/ký tự đặc biệt ở menu lựa chọn chính
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")