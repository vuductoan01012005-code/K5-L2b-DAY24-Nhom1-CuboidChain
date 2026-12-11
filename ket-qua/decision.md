# QC5 Decision Report — Day 24 CuboidChain

## 1. Thông tin chung

- Dự án: Day 24 — CuboidChain
- Phạm vi dữ liệu: 18 frames, từ `s01f01` đến `s01f18`
- Số lane: 3 (`L1`, `L2`, `L3`)
- Vòng đánh giá: Round 2
- Tài liệu tham chiếu:
  - `ket-qua/schedule_r2.csv`
  - `ket-qua/guideline_v1.md`
  - `ket-qua/audit_log_r2.csv`
  - `ket-qua/snapshots/`
  - `docs/qc5.csv`
  - `docs/qc5-frames.csv`

## 2. Mục tiêu QC5

QC5 nhằm đánh giá chất lượng cuboid sau Round 2, tập trung vào:

1. Hình học và vị trí cuboid.
2. Kích thước cuboid.
3. Số lượng điểm nằm trong cuboid.
4. Các trường hợp script cảnh báo nhưng chưa được xác nhận bằng kiểm tra trực quan.
5. Các trường hợp chưa đủ bằng chứng để kết luận.

## 3. Kết quả tham chiếu từ Round 1

Kết quả script Round 1 ghi nhận các nhóm cảnh báo chính:

| Rule | Mã lỗi | Nhận xét |
|---|---|---|
| R_DAY | E2 | Nhóm cảnh báo xuất hiện nhiều |
| R_SIZE | E3 | Có cảnh báo về kích thước |
| R_PTS | E6 | Có cảnh báo về số điểm |

Các cảnh báo trên là kết quả phát hiện tự động, chưa đồng nghĩa với lỗi annotation đã được xác nhận.

Trong dữ liệu `flags_eval_r1.csv` đã cung cấp, các dòng có `khop_audit=0`. Vì vậy cần đối chiếu snapshot và kiểm tra trực quan trước khi phân loại lỗi.

## 4. Phạm vi kiểm tra

- L1: `s01f01` đến `s01f06`
- L2: `s01f07` đến `s01f12`
- L3: `s01f13` đến `s01f18`

Các finding trong `qc5.csv` và `qc5-frames.csv` hiện là danh sách nháp chuyển đổi từ cảnh báo Round 1. Chúng chưa được xem là kết quả QC5 chính thức.

## 5. Tiêu chí ra quyết định

| Trạng thái | Điều kiện |
|---|---|
| PASS | Các lỗi nghiêm trọng đã được xử lý, mẫu QC đáp ứng guideline |
| HOLD | Còn finding cần kiểm tra hoặc thiếu bằng chứng |
| FAIL | Có lỗi nghiêm trọng chưa xử lý hoặc chất lượng không đáp ứng yêu cầu |

## 6. Quyết định hiện tại

**Trạng thái: HOLD — Chờ xác minh Round 2 và QC5.**

Lý do:

- Chưa có đầy đủ snapshot Round 2 (`r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`) để đối chiếu.
- Các finding hiện tại được chuyển từ cảnh báo Round 1, chưa xác nhận bằng kiểm tra trực quan.
- Chưa có kết quả lấy mẫu QC5 chính thức từ các file Round 2.
- Chưa có báo cáo đối chiếu Coach/Gold.

## 7. Công việc cần hoàn thành trước khi chốt

1. Hoàn thành snapshot Round 2 cho cả ba lane.
2. Chạy `checks.py` trên snapshot mới và ghi nhận kết quả.
3. Kiểm tra trực quan các cảnh báo chưa khớp audit.
4. Hoàn thiện `audit_log_r2.csv` bằng các lỗi thực tế đã xác nhận.
5. Lấy mẫu QC5 từ đúng `r2_L<n>_K2.csv`.
6. Hoàn thiện `qc5.csv` và `qc5-frames.csv`.
7. Đối chiếu Gold và cập nhật quyết định cuối cùng.

## 8. Kết luận

Tại thời điểm lập báo cáo, dự án chưa đủ bằng chứng để kết luận PASS hoặc FAIL. Quyết định HOLD được duy trì cho đến khi hoàn tất kiểm tra Round 2, QC5 và đối chiếu Gold.