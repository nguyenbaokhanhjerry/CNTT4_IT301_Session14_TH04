# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng  | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy                                               |
| ------------ | ----------------------- | ---------------------------- | ------------------------------------------------------------------------- |
| Quét vé    | Mã vé (chuỗi)        | Mời vào, ghế F07          | Vé không thuộc suất chiếu hoặc vé đã quét                       |
| Hoàn vé    | Mã vé (chuỗi)        | Hoàn vé thành công       | Vé không thuộc suất chiếu hoặc vé đã quét, không hoàn được |
| Thống kê 1 | Số 1                   | Đã vào k/n khách         | Không có                                                                |
| Thống kê 2 | Số 2                   | Danh sách vé chưa vào    | Không có                                                                |
| Thoát       | Số 4                   | In số khách đã vào      | Không có                                                                |

## 2. Luồng chương trình

- Tạo suất chiếu mẫu bằng make_show().
- Hiển thị menu và nhập lựa chọn.
- Nếu chọn 1 thì nhập mã vé và kiểm tra vé.
- Nếu vé hợp lệ thì thêm mã vé vào set scanned.
- Nếu chọn 2 thì nhập mã vé và kiểm tra trước khi hoàn.
- Nếu vé chưa quét thì xóa vé khỏi dict.
- Nếu chọn 3 thì hiển thị menu thống kê.
- Nếu chọn 4 thì in số khách đã vào và kết thúc.
- Nếu nhập sai thì thông báo lỗi và quay lại menu.

## 3. Sau từng thao tác

| Thao tác         | scanned        | Số vé của suất | Kết quả                           |
| ----------------- | -------------- | ------------------ | ----------------------------------- |
| Ban đầu         | Rỗng          | 8                  | Tạo suất chiếu                   |
| Quét LT1001      | LT1001         | 8                  | Mời vào ghế F07                  |
| Quét lại LT1001 | LT1001         | 8                  | Báo vé đã quét                 |
| Quét LT2001      | LT1001         | 8                  | Báo vé không thuộc suất chiếu |
| Quét LT1003      | LT1001, LT1003 | 8                  | Mời vào ghế G01                  |
| Hoàn LT1002      | LT1001, LT1003 | 7                  | Hoàn vé thành công              |

## 4. Dict, set và Big-O

- Dict dùng để lưu mã vé và ghế ngồi. Dict giúp tìm vé nhanh và giữ thứ tự bán.
- Set dùng để lưu vé đã quét, không bị trùng mã vé và kiểm tra nhanh.
- scan có độ phức tạp O(1) trung bình.
- refund có độ phức tạp O(1) trung bình.
- not_arrived có độ phức tạp O(n) vì phải duyệt các vé để tìm vé chưa vào.
