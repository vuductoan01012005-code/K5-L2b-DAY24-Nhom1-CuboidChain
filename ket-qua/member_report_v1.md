# MEMBER REPORT V1
## Day 24 — CuboidChain

## 1. Thông tin thành viên

- Thành viên: Vũ Đức Toàn
- Dự án: Day 24 — CuboidChain
- Giai đoạn: Round 1
- Phạm vi: Annotation, kiểm tra cuboid và đánh giá cảnh báo tự động.

## 2. Mục tiêu

- Kiểm tra chất lượng cuboid sau quá trình annotation.
- Đối chiếu kết quả giữa các lượt kiểm tra.
- Sử dụng script để phát hiện các trường hợp bất thường.
- Ghi nhận lỗi và chuẩn bị dữ liệu cho Round 2.
- Cải thiện tính nhất quán trong quy trình QC.

## 3. Công việc đã thực hiện

### 3.1. Quản lý snapshot

Đã làm việc với các snapshot Round 0 và Round 1:

- `r0_L1.csv`
- `r0_L2.csv`
- `r0_L3.csv`
- `r1_L1_T.csv`
- `r1_L1_K1.csv`
- `r1_L1_K2.csv`
- `r1_L2_T.csv`
- `r1_L2_K1.csv`
- `r1_L2_K2.csv`
- `r1_L3_T.csv`
- `r1_L3_K1.csv`
- `r1_L3_K2.csv`

Các snapshot được sử dụng để theo dõi dữ liệu cuboid theo lane
và từng lượt annotation/kiểm tra.

### 3.2. Đánh giá cảnh báo bằng script

Đã sử dụng `script_eval.py` để đối chiếu kết quả script với audit log.

Các nhóm cảnh báo được ghi nhận:

| Rule | Mã lỗi | Nhận xét |
|---|---|---|
| R_DAY | E2 | Xuất hiện nhiều trong dữ liệu kiểm tra |
| R_SIZE | E3 | Xuất hiện ở một số cuboid |
| R_PTS | E6 | Xuất hiện ở một số trường hợp |

Các cảnh báo được ghi nhận tại cả ba lane L1, L2 và L3.

### 3.3. Kiểm tra kết quả đối chiếu

Trong dữ liệu `flags_eval_r1.csv` đã kiểm tra, các dòng có:

- `khop_audit = 0`

Điều này cho thấy cảnh báo chưa được ghép với bản ghi audit tương ứng.

Vì vậy, cần kiểm tra trực quan snapshot để phân biệt:

- Lỗi annotation thực tế.
- Cảnh báo sai của script.
- Trường hợp chưa đủ bằng chứng để kết luận.

Không sử dụng riêng kết quả script để kết luận chất lượng cuboid.

## 4. Các vấn đề phát hiện

### 4.1. Vấn đề về vị trí

Một số cuboid bị cảnh báo bởi rule E2.
Cần kiểm tra vị trí và quan hệ hình học của cuboid trên frame.

### 4.2. Vấn đề về kích thước

Một số cuboid bị cảnh báo E3.
Cần đối chiếu kích thước cuboid với đối tượng trong point cloud.

### 4.3. Vấn đề về số lượng điểm

Một số cuboid bị cảnh báo E6.
Cần xem xét số lượng điểm nằm trong cuboid và ảnh hưởng của hiện tượng che khuất.

## 5. Khó khăn

- Số lượng cảnh báo cần kiểm tra tương đối nhiều.
- Một box có thể xuất hiện nhiều loại cảnh báo.
- Cần tránh đếm trùng khi tổng hợp kết quả từ nhiều snapshot.
- Một số cảnh báo chưa có audit tương ứng.
- Việc nhầm frame hoặc box ID có thể ảnh hưởng đến kết quả so sánh.

## 6. Bài học kinh nghiệm

- Luôn kiểm tra đúng frame và box ID.
- Không gộp các cảnh báo từ nhiều snapshot thành số lỗi duy nhất nếu chưa khử trùng lặp.
- Phải có bằng chứng trực quan trước khi xác nhận lỗi.
- Giữ nguyên snapshot gốc để có thể so sánh trước và sau chỉnh sửa.
- Sử dụng thống nhất guideline và mã lỗi giữa các thành viên.

## 7. Kế hoạch cải thiện ở Round 2

1. Sử dụng `schedule_r2.csv` để phân công lượt kiểm tra.
2. Giữ nguyên phạm vi frame của từng lane.
3. Thực hiện kiểm tra các cuboid theo guideline.
4. Chỉ sửa lỗi đã xác nhận hoặc CR được duyệt.
5. Chạy lại `checks.py` trên snapshot mới.
6. Ghi nhận các lỗi đã sửa và các cảnh báo còn tồn tại.
7. Chuẩn bị dữ liệu cho QC5.

## 8. Kết luận

Round 1 giúp tôi hiểu rõ hơn cách kết hợp kiểm tra thủ công
với công cụ phát hiện lỗi tự động.

Các rule E2, E3 và E6 hỗ trợ xác định những cuboid cần chú ý.
Tuy nhiên, kết quả script vẫn cần được xác minh bằng kiểm tra trực quan.

Ở Round 2, mục tiêu là cải thiện quy trình kiểm tra,
giảm lỗi annotation và đảm bảo dữ liệu có thể truy vết
thông qua snapshot, audit log và kết quả QC.