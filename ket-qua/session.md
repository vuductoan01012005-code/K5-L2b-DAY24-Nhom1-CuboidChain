
# SESSION LOG — DAY 24: CUBOIDCHAIN

## 1. Thông tin phiên làm việc

- **Bài lab:** Day 24 — CuboidChain
- **Round:** Round 1
- **Lane:** L2
- **Ngày thực hiện:** 11/12/2026
- **Công cụ annotation:** CVAT
- **CVAT URL:** http://localhost:8080

## 2. Phạm vi dữ liệu

Lane L2 gồm 6 frame:

| STT | Frame |
|---|---|
| 1 | s01f07 |
| 2 | s01f08 |
| 3 | s01f09 |
| 4 | s01f10 |
| 5 | s01f11 |
| 6 | s01f12 |

## 3. Phân công

| Lane | Lượt | Người phụ trách |
|---|---|---|
| L2 | T | TA/TB theo schedule.csv |
| L2 | K1 | TC theo schedule.csv |
| L2 | K2 | TA theo schedule.csv |

## 4. Môi trường thực hiện

- OS: Windows 11
- Terminal: PowerShell
- Python environment: `.venv`
- Annotation platform: CVAT
- Project: `K5-L2b-DAY24-Nhom1-CuboidChain`

## 5. Các công việc đã thực hiện

- Đã thiết lập môi trường Python và CVAT local.
- Đã xuất các snapshot Round 0 và Round 1 cho lane L2.
- Đã kiểm tra số lượng cuboid trong các snapshot.
- Phát hiện một số frame ngoài phạm vi L2 xuất hiện trong snapshot.
- Đã tạo file `ket-qua/audit_log_r1.csv` từ template.

## 6. Các vấn đề cần xử lý

- Rà soát lại frame `s02f01`, `s02f02`, `s02f03` xuất hiện trong snapshot.
- Đối chiếu dữ liệu với `schedule.csv`.
- Kiểm tra lại annotation trước khi xuất snapshot chính thức.
- Bổ sung audit log dựa trên kết quả review thực tế.
- Hoàn thiện `guideline_v0.md`.

## 7. Kế hoạch tiếp theo

1. Kiểm tra dữ liệu frame trong CVAT.
2. Hoàn thiện annotation cho đủ 6 frame thuộc L2.
3. Review các cuboid và ghi nhận lỗi.
4. Cập nhật `audit_log_r1.csv`.
5. Hoàn thiện guideline.
6. Chạy lại checkpoint Round 1.

## 8. Ghi chú

Chỉ ghi nhận lỗi, box ID và kết quả sửa khi đã được xác nhận từ dữ liệu annotation hoặc quá trình review. Không sử dụng dữ liệu giả lập làm kết quả kiểm thử chính thức.
