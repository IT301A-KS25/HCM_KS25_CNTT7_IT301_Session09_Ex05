# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --------- | ------------------- | ------------------------ | ----------------------- |
|Xem thông báo mới nhất|k: int|Danh sách gồm k thông báo mới nhất|số thông báo phải là số nguyên dương|
|Thêm thông báo|text: str|Nội dung đã thêm, cập nhật số lượng thông báo|Thông báo phải có từ 1 đến 60 ký tự|
|Xem theo thứ tự|i: int|Nội dung thông báo thứ i|thứ tự phải từ 1 đến <size>|
|Đo thêm đầu|sizes: các giá trị n|Thời gian thêm đầu của list và linked list (ms)|Không có trường hợp sai trong hàm đo|
|Đo đọc vị trí|sizes, probes|Thời gian thêm đầu của list và linked list (ms)|Không có trường hợp sai trong hàm đo|
|Thoát|Chọn 5|Cảm ơn bạn đã mua sắm trên Tiki!|không có|

## 2. Luồng chương trình
make_feed() tạo bảng thông báo mẫu
lặp
    hiện menu 5 chức năng
    nhập 1 - 5

        Chọn 1. 
            Nhập k
            Kiểm tra k
            Lấy k thông báo mới nhất
            In kết quả
        Chọn 2.  
            Nhập nội dung
            Kiểm tra nội dung
            Thêm thông báo vào đầu
            In số lượng thông báo
        Chọn 3. 
            Nhập vị trí i
            Kiểm tra vị trí
            Lấy thông báo tại vị trí i
            In kết quả
        Chọn 4. 
            Hiển thị menu đo hiệu năng
            Nhập lựa chọn phép đo
            Thực hiện phép đo tương ứng
            In kết quả
        Chọn 5.
            In lời cảm ơn
            KẾT THÚC
        không hợp lệ
            In thông báo lỗi


## 3. Big-O

| Thao tác     | list | Danh sách liên kết | Lý do |
| ------------ | ---- | ------------------ | ----- |
| Thêm vào đầu | O(n) |       O(1)         | List phải dịch chuyển phần tử; Linked List chỉ thay đổi liên kết |
| Đọc vị trí i | O(1) |       O(n)         | List truy cập trực tiếp bằng index; Linked List phải duyệt từ head|

## 4. Số đo trên máy bạn

Phiên bản Python, máy đo: Python 3.14.5, Windows 11

| Phép đo | n   | list (ms) | Danh sách liên kết (ms) |
| ------- | --- | --------- | ----------------------- |
|Thêm vào đầu|10.000|15.25|3.46|
|Thêm vào đầu|20.000|68.72|5.57|
|Thêm vào đầu|40.000|234.97|8.93|
|Đọc theo vị trí|2.000|0.01|5.69|
|Đọc theo vị trí|4.000|0.01|14.95|
|Đọc theo vị trí|8.000|0.01|27.36|

## 5. Kết luận

Thêm vào đầu: Danh sách liên kết nhanh hơn list Python. Khi số phần tử tăng, thời gian của list tăng mạnh, còn danh sách liên kết tăng ít hơn.

Đọc theo vị trí: List Python nhanh hơn rất nhiều vì truy cập trực tiếp bằng chỉ số. Danh sách liên kết phải duyệt từ head đến vị trí cần tìm nên thời gian tăng theo số phần tử.

Độ phức tạp:
- Thêm đầu: List Python O(n), danh sách liên kết O(1).
- Đọc theo vị trí: List Python O(1), danh sách liên kết O(n).