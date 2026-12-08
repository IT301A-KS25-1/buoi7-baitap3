Phân tích và thiết kế: dọn đơn Pharmacity
1. Input / Output
Chức năng	Dữ liệu nhập (kiểu)	Kết quả in ra khi hợp lệ	Thông báo trong các bẫy
Xem danh sách đơn	orders (list)	Hiển thị mã đơn, trạng thái, số tiền và tổng số đơn	Chưa có đơn nào.
Nhận đơn	code (str), amount_text (str)	Thêm đơn mới vào cuối danh sách với trạng thái MOI	Mã đơn phải có dạng PC và 4 chữ số; Số tiền phải là số nguyên dương
Hủy đơn	code (str)	Chuyển các đơn cùng mã đang MOI thành HUY, trả về số đơn đã hủy	Không có đơn <MÃ> đang chờ
Dồn đơn hủy về cuối	orders (list)	Đưa đơn MOI lên đầu, đơn HUY về cuối; trả về số đơn MOI và số lần gán	Không có lỗi đặc biệt
Bỏ đơn hủy	orders (list)	Xóa các đơn HUY khỏi danh sách tại chỗ, trả về số đơn đã bỏ	Danh sách rỗng thì trả về 0
Gộp đơn trùng liền nhau	orders (list)	Giữ đơn đầu tiên của mỗi nhóm mã trùng liền nhau, trả về số đơn đã bỏ	Danh sách rỗng thì trả về 0
Đảo ngược danh sách	orders (list)	Đảo thứ tự đơn hàng ngay trên danh sách ban đầu	Danh sách rỗng hoặc có một đơn thì không thay đổi

2. Luồng chương trình
1. Khởi tạo danh sách đơn hàng bằng make_orders().
2. Hiển thị menu chính gồm 5 chức năng.
3. Người dùng chọn chức năng:
   - 1 – Xem danh sách: gọi show_orders() để hiển thị các đơn.
   - 2 – Nhận đơn: nhập mã đơn và số tiền, gọi add_order() để kiểm tra dữ liệu rồi thêm đơn mới.
   - 3 – Hủy đơn: nhập mã đơn, gọi cancel_order() để chuyển trạng thái từ MOI sang HUY.
   - 4 – Dọn danh sách: hiển thị menu phụ:
     - Chọn 1: gọi drop_cancelled() để bỏ đơn đã hủy.
     - Chọn 2: gọi merge_duplicates() để gộp đơn trùng liền nhau.
     - Chọn 3: gọi reverse_in_place() để đảo ngược danh sách.
     - Chọn 4: quay lại menu chính.
   - 5 – Thoát: kết thúc chương trình.
4. Nếu dữ liệu nhập không hợp lệ, chương trình bắt lỗi ValueError và hiển thị thông báo.
5. Tiếp tục hiển thị menu cho đến khi người dùng chọn thoát.
3. Chạy tay compact
Danh sách ban đầu:
[    ["PC1001", "MOI", 120000],    ["PC1002", "HUY", 45000],    ["PC1003", "MOI", 89000],    ["PC1003", "MOI", 89000],    ["PC1004", "HUY", 230000],    ["PC1005", "MOI", 56000],    ["PC1005", "MOI", 56000],    ["PC1005", "MOI", 56000],    ["PC1006", "MOI", 310000]]



Quy ước:
- read_idx: chỉ số đọc, duyệt từng phần tử.
- write_idx: vị trí ghi đơn MOI tiếp theo.
- Chỉ gán khi read_idx khác write_idx.
- Trong code hiện tại, mỗi lần hoán đổi hai phần tử được tính là 2 lần gán vào list.
Chỉ số đọc	Chỉ số ghi	Danh sách mã sau bước	Số lần gán
0	0	PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006	0
1	1	PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006	0
2	1	PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006	2
3	2	PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006	4
4	3	PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006	4
5	3	PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006	6
6	4	PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006	8
7	5	PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006	10
8	6	PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004	12

Kết quả sau khi chạy compact():
- Số đơn MOI: 7.
- Số đơn HUY: 2.
- Số lần gán phần tử vào list: 12.
- Các đơn MOI được giữ nguyên thứ tự ban đầu.
4. remove trong vòng lặp và dồn tại chỗ
Cách	Số phần tử bị dịch	Big-O
remove trong vòng lặp	Có thể phải dịch nhiều phần tử sau mỗi lần xóa; trường hợp xấu có thể lên đến khoảng \(O(n^2)\)	\(O(n^2)\)
Dồn tại chỗ	Duyệt danh sách một lượt, mỗi phần tử được xét một lần và chỉ ghi khi cần	\(O(n)\)

Giải thích:
- remove() xóa một phần tử thì các phần tử phía sau phải dịch sang trái để lấp chỗ trống. Nếu xóa nhiều phần tử liên tiếp, việc dịch chuyển lặp lại gây tốn thời gian.
- Dồn tại chỗ sử dụng hai chỉ số read_idx và write_idx. Chỉ số đọc tìm đơn cần giữ, chỉ số ghi xác định vị trí đặt đơn đó.
- Sau khi dồn xong, dùng del orders[kept_count:] để cắt phần đuôi một lần. Thao tác này không nằm trong vòng lặp nên không làm tăng độ phức tạp lên \(O(n^2)\).