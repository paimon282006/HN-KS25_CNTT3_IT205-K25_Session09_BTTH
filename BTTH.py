branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo",
]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    match choice:
        case "4":
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break

        case "1":
            print(f"\n{"CHI NHÁNH":<25} | {"DOANH THU (VNĐ)":<18} | {"TRẠNG THÁI":<12}")
            print("-" * 61)

            for i in range(len(branch_names)):
                status = "Đạt" if target_achieved[i] else "Không Đạt"
                print(
                    f"{branch_names[i]:<25} | {daily_revenues[i]:<18,} | {status:<12}"
                )

            print("-" * 61)
            total_revenue = sum(daily_revenues)
            print(f"Tổng doanh thu toàn hệ thống: {total_revenue:,} VNĐ")

        case "2":
            max_revenue = max(daily_revenues)
            max_index = daily_revenues.index(max_revenue)
            max_branch = branch_names[max_index]

            min_revenue = min(daily_revenues)
            min_index = daily_revenues.index(min_revenue)
            min_branch = branch_names[min_index]

            print(
                f"\nChi nhánh có doanh thu CAO NHẤT: {max_branch} ({max_revenue:,} VNĐ)"
            )
            print(
                f"Chi nhánh có doanh thu THẤP NHẤT: {min_branch} ({min_revenue:,} VNĐ)"
            )

        case "3":
            failed_branches = []

            for i in range(len(target_achieved)):
                if not target_achieved[i]:
                    failed_branches.append(branch_names[i])

            print("\nDanh sách các cơ sở kém (Không đạt chỉ tiêu):")
            print(failed_branches)

        case _:
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại (từ 1 đến 4)!")
