"""
================================================================================
(1) PHÂN TÍCH LỖI
================================================================================
1. Tuple product_info ban đầu có bao nhiêu phần tử?
   => Có 4 phần tử.

2. Phần tử "SP001" đang nằm ở index nào?
   => Nằm ở index 0.

3. Vì sao dòng sau lấy sai mã sản phẩm? `product_code = product_info[1]`
   => Vì Python bắt đầu đếm index từ 0. Index 1 là của "Áo polo nam".
      Để lấy đúng mã sản phẩm "SP001", phải dùng index 0.

4. Phần tử "Áo polo nam" đang nằm ở index nào?
   => Nằm ở index 1.

5. Vì sao dòng sau lấy sai tên sản phẩm? `product_name = product_info[2]`
   => Vì index 2 tương ứng với phần tử thứ ba là "Size L", chứ không phải tên sản phẩm.
      Để lấy đúng tên sản phẩm, phải dùng index 1.

6. Vì sao dòng sau gây lỗi? `product_length = product_info.length()`
   => Vì đối tượng tuple trong Python không có phương thức (method) nào tên là `.length()`.

7. Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
   => Cần dùng hàm toàn cục `len(product_info)`.

8. Vì sao dòng sau không hợp lệ? `product_info[3] = 279000`
   => Vì tuple là kiểu dữ liệu bất biến (immutable). Khi đã khởi tạo, các phần tử
      bên trong nó không thể bị thay đổi, thêm hoặc xóa trực tiếp thông qua toán tử gán `=`.

9. Tuple có cho phép sửa trực tiếp phần tử không?
   => Không. Tuple hoàn toàn không cho phép chỉnh sửa trực tiếp phần tử.

10. Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
    => Cần phải tạo ra một tuple mới. Cách đơn giản nhất là trích xuất các phần tử cũ
       kết hợp với giá trị mới, hoặc chuyển sang kiểu dữ liệu danh sách (list) để sửa đổi 
       rồi ép kiểu ngược lại thành tuple.
================================================================================
"""

# ================================================================================
# (2) SỬA LỖI - SOURCE CODE CHUẨN HÓA
# ================================================================================

# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# SỬA LỖI: Lấy mã sản phẩm (Thay index 1 thành index 0)
product_code = product_info[0]

# SỬA LỖI: Lấy tên sản phẩm (Thay index 2 thành index 1)
product_name = product_info[1]

# SỬA LỖI: Đếm số lượng thông tin sản phẩm (Thay .length() thành hàm len())
product_length = len(product_info)

# SỬA LỖI: Cập nhật giá bán bằng cách tạo một tuple mới (Không sửa trực tiếp)
product_info = (product_info[0], product_info[1], product_info[2], 279000)

# Hiển thị kết quả ra màn hình Console theo đúng yêu cầu bài toán
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)
