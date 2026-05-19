# Phân tích
# Lỗi nằm ở dòng: total_budget = salary
#
# Vì dòng này nằm TRONG vòng lặp, mỗi lần lặp nó GÁN LẠI
# total_budget bằng salary vừa nhập, thay vì CỘNG DỒN vào.
# Kết quả: sau 3 lần lặp, total_budget chỉ giữ lương của
# nhân viên cuối cùng (nhân viên số 3 = 6.000.000 VNĐ).
#
# Cách sửa: đổi   total_budget = salary
#            thành total_budget += salary

# Khởi tạo tổng ngân sách = 0 (chỉ khởi tạo 1 lần, ngoài vòng lặp)
total_budget = 0

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)

    # Nhập mức lương
    salary = int(input("  Nhập mức lương (VNĐ): "))

    # Cộng DỒN lương vào tổng ngân sách (+=, không phải =)
    total_budget += salary

# In kết quả sau khi đã xử lý đủ 3 nhân viên
print("\n--> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VNĐ")