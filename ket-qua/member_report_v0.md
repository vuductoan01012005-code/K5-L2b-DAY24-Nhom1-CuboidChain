# MEMBER REPORT V0
## Day 24 — CuboidChain

## 1. Thông tin thành viên

- Thành viên: Nguyễn Thanh Sơn
- Dự án: Day 24 — CuboidChain
- Giai đoạn: Round 0
- Phạm vi tham gia: Kiểm tra và xử lý dữ liệu cuboid 3D.

## 2. Mục tiêu công việc

- Làm quen với dữ liệu point cloud và cuboid annotation.
- Kiểm tra tính hợp lệ của dữ liệu đầu vào.
- Xác định các cuboid cần chú ý trong quá trình kiểm tra.
- Chuẩn bị dữ liệu cho các vòng kiểm tra tiếp theo.
- Phối hợp với thành viên khác để thống nhất quy trình làm việc.

## 3. Phạm vi dữ liệu

Dự án được chia thành ba lane:

| Lane | Frame |
|---|---|
| L1 | s01f01 - s01f06 |
| L2 | s01f07 - s01f12 |
| L3 | s01f13 - s01f18 |

Tổng phạm vi dự án gồm 18 frame.

## 4. Công việc đã thực hiện

### 4.1. Chuẩn bị dữ liệu

- Kiểm tra cấu trúc thư mục dự án.
- Xác định phạm vi frame theo từng lane.
- Kiểm tra các file snapshot được tạo trong quá trình annotation.
- Làm quen với định dạng CSV chứa thông tin cuboid.

### 4.2. Kiểm tra annotation

- Quan sát thông tin cuboid trên các frame.
- Kiểm tra ID và thông tin class.
- Chú ý các trường hợp cuboid có hình dạng hoặc kích thước bất thường.
- Ghi nhận những trường hợp cần kiểm tra lại.

### 4.3. Phối hợp nhóm

- Sử dụng schedule để xác định phạm vi công việc.
- Phối hợp giữa người annotation và người kiểm tra.
- Chuẩn bị dữ liệu phục vụ so sánh giữa các lượt annotation.

## 5. Khó khăn gặp phải

- Một số cuboid cần được kiểm tra trực quan thay vì chỉ dựa vào script.
- Việc đối chiếu giữa các snapshot cần đảm bảo đúng frame và đúng box ID.
- Cần thống nhất cách ghi nhận lỗi để tránh trùng lặp.
- Một số cảnh báo tự động chưa có bản ghi audit tương ứng.

## 6. Kết quả và bài học

Qua Round 0, tôi đã làm quen với:

- Cấu trúc dữ liệu cuboid 3D.
- Cách quản lý frame theo lane.
- Quy trình lưu snapshot.
- Vai trò của annotation, review và audit.
- Tầm quan trọng của việc sử dụng cùng một guideline khi kiểm tra.

## 7. Hướng cải thiện

- Kiểm tra kỹ frame và box ID trước khi chỉnh sửa.
- Ghi nhận lỗi ngay khi phát hiện.
- Không tự động xem cảnh báo script là lỗi đã xác nhận.
- Giữ lại snapshot trước và sau khi chỉnh sửa.
- Thống nhất cách đánh giá giữa các thành viên.

## 8. Kết luận

Round 0 giúp tôi nắm được cấu trúc dữ liệu và quy trình làm việc
của dự án CuboidChain. Đây là cơ sở để tiếp tục tham gia kiểm tra,
đối chiếu và cải thiện chất lượng annotation ở Round 1 và Round 2.