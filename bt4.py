# (1) PHÂN TÍCH & ĐỀ XUẤT GIẢI PHÁP
# 1. Phân tích Input / Output
# Input
# Người dùng nhập:
# Số lượng nhân sự mới trong tháng.
# Dữ liệu nhập từ bàn phím bằng hàm input() nên ban đầu có kiểu:
# string
# Sau đó cần chuyển sang:
# int
# để kiểm tra điều kiện hợp lệ.
# Điều kiện hợp lệ
# Số lượng nhân sự phải:
# Là số nguyên
# Lớn hơn 0
# Ví dụ hợp lệ:
# 1
# 5
# 10
# Ví dụ không hợp lệ:
# 0
# -3
# -10
# Output
# Trường hợp nhập sai
# Hệ thống hiển thị lỗi:
# [LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.
# Trường hợp nhập đúng
# Hệ thống hiển thị:
# [THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho 8 nhân sự mới!
# 2. Đề xuất 2 giải pháp validation loop
#
# Giải pháp 1: Dùng while True
# Ý tưởng
# Tạo vòng lặp vô hạn bằng while True
# Nếu nhập đúng:
# dùng break để thoát
# Nếu nhập sai:
# báo lỗi
# nhập lại
# Ví dụ
# while True:
#
#     number = int(input("Nhập số lượng: "))
#
#     if number > 0:
#         break
#     else:
#         print("Nhập sai")
# Ưu điểm
# Code ngắn gọn
# Dễ mở rộng
# Phổ biến trong thực tế
# Nhược điểm
# Người mới học có thể hơi khó hiểu ở từ khóa break
#
# Giải pháp 2: Dùng biến điều kiện
# Ý tưởng
# Tạo biến kiểm tra:
# is_valid = False
# Chỉ khi nhập đúng mới đổi thành:
# True
# Ví dụ
# is_valid = False
#
# while is_valid == False:
#
#     number = int(input("Nhập số lượng: "))
#
#     if number > 0:
#         is_valid = True
#     else:
#         print("Nhập sai")
# Ưu điểm
# Dễ đọc
# Gần với ngôn ngữ tự nhiên
# Nhược điểm
# Dài hơn
# Phải dùng thêm biến phụ
# 3. Bảng so sánh hai giải pháp
# Tiêu chí	      |while True	    |Biến điều kiện
# Độ ngắn gọn     |	Cao	            |Trung bình
# Dễ hiểu         |	Khá dễ	        |Rất dễ
# Phổ biến thực tế|	Rất phổ biến	|Ít phổ biến hơn
# Dễ mở rộng      |	Tốt	            |Trung bình
# Tối ưu code     |	Tốt	            |Trung bình
# 4. Chốt lựa chọn
# Giải pháp được chọn
#
#  Dùng while True
#
# Lý do
# Code ngắn gọn hơn
# Được sử dụng rất nhiều trong thực tế
# Dễ thêm điều kiện kiểm tra sau này
# Thích hợp cho bài toán nhập liệu liên tục đến khi hợp lệ
# (2) TRIỂN KHAI CODE PYTHON

print("=== HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ===")

# Vòng lặp yêu cầu nhập đến khi hợp lệ
while True:

    # Nhập số lượng nhân sự mới
    so_luong_nhan_su = int(
        input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    )

    # Kiểm tra dữ liệu
    if so_luong_nhan_su > 0:

        print(
            f"\n[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {so_luong_nhan_su} nhân sự mới!"
        )

        print("=== CHƯƠNG TRÌNH KẾT THÚC ===")

        # Thoát vòng lặp
        break

    else:

        print(
            "[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.\n"
        )