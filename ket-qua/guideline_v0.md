
# GUIDELINE V0 — 3D CUBOID ANNOTATION

## 1. Mục đích

Tài liệu quy định cách tạo và rà soát annotation 3D dạng cuboid trong bài lab Day 24 — CuboidChain.

Mục tiêu:
- Đảm bảo annotation nhất quán giữa các thành viên.
- Đảm bảo chất lượng cuboid giữa các frame.
- Thống nhất quy trình review và ghi nhận lỗi.


## 2. Phạm vi dữ liệu

Nhóm thực hiện annotation trên tổng cộng 18 frame, được đánh số từ `s01f01` đến `s01f18`.

### Danh sách frame

| Lane | Các frame | Số lượng |
|---|---|---:|
| L1 | s01f01 – s01f06 | 6 |
| L2 | s01f07 – s01f12 | 6 |
| L3 | s01f13 – s01f18 | 6 |
| **Tổng** | **s01f01 – s01f18** | **18** |

### Nguyên tắc phân công

- Mỗi thành viên thực hiện đúng lane và frame được phân công trong `schedule.csv`.
- Không annotation nhầm frame giữa các lane.
- Khi xuất snapshot, phải kiểm tra frame thuộc đúng lane.
- Không đưa frame ngoài phạm vi `s01f01` đến `s01f18` vào kết quả của nhóm.
- Các lượt T, K1, K2 phải tuân theo phân công trong `schedule.csv`.
ng.

## 3. Quy tắc gán nhãn

1. Chỉ sử dụng các label đã được khai báo trong task CVAT.
2. Không tự tạo class mới hoặc đổi tên class.
3. Chọn class dựa trên đặc điểm quan sát được của đối tượng.
4. Không tự suy đoán class khi không đủ thông tin.
5. Nếu không xác định được class, ghi nhận để reviewer kiểm tra.

## 4. Quy tắc đặt 3D Cuboid

1. Cuboid phải bao quanh đối tượng mục tiêu sát nhất có thể.
2. Hạn chế để cuboid chứa quá nhiều nền hoặc vật thể lân cận.
3. Tâm cuboid phải phù hợp với vị trí 3D của đối tượng.
4. Các kích thước `length`, `width`, `height` phải là số dương.
5. Không để kích thước bằng 0, âm hoặc giá trị không hợp lệ.
6. Cuboid phải thẳng đứng theo quy ước của bài lab.
7. Góc nghiêng quanh trục X và Y phải bằng 0 theo yêu cầu của pipeline kiểm tra.
8. Góc `yaw` phải thể hiện đúng hướng của đối tượng.

## 5. Đối tượng bị che khuất

- Chỉ annotation khi có đủ căn cứ từ dữ liệu.
- Không tự suy diễn kích thước phần bị che khuất nếu không có quy định.
- Ghi nhận trạng thái che khuất theo thuộc tính của task nếu được yêu cầu.
- Trường hợp không chắc chắn cần chuyển cho reviewer xác nhận.

## 6. Tính nhất quán giữa các frame

- Giữ class nhất quán cho cùng loại đối tượng.
- Kiểm tra sự thay đổi vị trí và hướng của đối tượng giữa các frame.
- Không sao chép nguyên cuboid từ frame trước nếu đối tượng đã thay đổi vị trí.
- Không sử dụng frame ngoài phạm vi phân công để thay thế frame bị thiếu.

## 7. Quy trình Review

Reviewer cần kiểm tra:

- [ ] Frame có thuộc đúng lane theo `schedule.csv`.
- [ ] Class được gán chính xác.
- [ ] Cuboid bao quanh đúng đối tượng.
- [ ] Tâm cuboid hợp lý.
- [ ] Kích thước cuboid hợp lý.
- [ ] Cuboid không bị nghiêng sai quy định.
- [ ] Góc yaw phù hợp với hướng đối tượng.
- [ ] Thuộc tính che khuất chính xác.
- [ ] Không có cuboid trùng lặp hoặc gán nhầm đối tượng.

## 8. Ghi nhận lỗi

Các lỗi được ghi vào `audit_log_r1.csv`.

Thông tin cần ghi nhận:

- `round`: Vòng annotation.
- `lat`: Lane thực hiện.
- `frame`: Frame xảy ra lỗi.
- `box_id`: ID cuboid bị lỗi.
- `class`: Class của đối tượng.
- `tac_gia`: Người tạo annotation.
- `nguoi_kiem`: Người review.
- `luot`: Lượt kiểm tra.
- `ma_loi`: Mã lỗi theo quy định của lab.
- `muc`: Mức độ lỗi.
- `da_sua`: Trạng thái sửa lỗi.
- `nguon_loi`: Nguồn phát hiện lỗi.
- `ghi_chu`: Mô tả lỗi và cách xử lý.

Chỉ ghi nhận lỗi đã được xác nhận qua quá trình review thực tế.

## 9. Kiểm tra trước khi xuất Snapshot

1. Kiểm tra đúng task CVAT.
2. Kiểm tra đầy đủ frame thuộc lane.
3. Kiểm tra không có frame ngoài phạm vi.
4. Kiểm tra annotation ở dạng 3D cuboid.
5. Kiểm tra các giá trị hình học hợp lệ.
6. Xuất snapshot theo đúng tên quy định.
7. Chạy checkpoint và xử lý các lỗi được báo.

## 10. Các nội dung cần xác nhận

- Danh sách class chính thức.
- Hệ trục tọa độ và đơn vị đo.
- Quy ước góc yaw.
- Quy tắc xử lý đối tượng bị che khuất.
- Bộ mã lỗi và mức độ lỗi.
- Quy ước ghi nhận người annotation và reviewer.

---

**Phiên bản:** v0  
**Dự án:** Day 24 — CuboidChain  
**Lane:** L2  
**Ngày tạo:** 11/12/2026
