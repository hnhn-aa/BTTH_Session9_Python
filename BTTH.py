branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] # (Đơn vị: VNĐ)
target_achieved = [True, True, False, True, False] # (True là Đạt chỉ tiêu, False là Không đạt)

choice = ""

while choice != "4":
    choice = input('''
    ===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
    1. Hiển thị báo cáo doanh thu tổng hợp
    2. Thống kê chi nhánh Cao nhất / Thấp nhất
    3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
    4. Thoát chương trình
    ================================================
    Nhập lựa chọn của bạn (1-4): ''')

    match choice:
        case "1":
            print(f"{"Tên cơ sở":<30} | {"Doanh thu":<15} | {"Trạng thái":<10}")
            print("-" * 61)
            for i,branch  in enumerate(branch_names):
                print(f"{branch:<30} | {daily_revenues[i]:<15} | {"Đạt" if target_achieved[0] == True else "Không đạt":<10}")
            print("-" * 61)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues)} VND")
        case "2":
            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)

            max_branch = branch_names[daily_revenues.index(max_revenue)]
            min_branch = branch_names[daily_revenues.index(min_revenue)]

            print("--- THỐNG KÊ CƠ SỞ NỔI BẬT ---")
            print(f"- Cơ sở có doanh thu CAO NHẤT: {max_branch} ({max_revenue} VND)")
            print(f"- Cơ sở có doanh thu THẤP NHẤT: {min_branch} ({min_revenue} VND)")
        case "3":
            failed_branches = []
            for index, value in enumerate(target_achieved):
                if not value:
                    failed_branches.append(branch_names[index])
            print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
            print(failed_branches)
        case "4":
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        case _:
            print("[Lỗi] Lựa chọn không hợp lệ! Vui lòng nhập lại số từ 1 đến 4!")