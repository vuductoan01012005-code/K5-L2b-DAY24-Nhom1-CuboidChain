# GUIDELINE V1 — DAY24 CUBOIDCHAIN

**Phiên bản:** v1.0  
**Trạng thái:** Dự thảo Round 2 — chờ nhóm xác nhận  
**Phạm vi:** L1, L2, L3 — 18 frame  
**Dữ liệu:** Data-VF / Cuboid Annotation

---

## 1. Mục tiêu

Thống nhất quy trình annotation và kiểm tra chất lượng cuboid giữa các thành viên trong nhóm.

Guideline v1 được xây dựng dựa trên các vấn đề QC được phát hiện trong Round 1, tập trung vào:

- Quy tắc kiểm tra đáy cuboid.
- Quy tắc kiểm tra kích thước cuboid.
- Quy tắc kiểm tra số điểm trong hộp.

Mục tiêu là giảm lỗi annotation, tăng tính nhất quán giữa người tạo và người kiểm tra.

## 2. Phạm vi dữ liệu

| Lane | Frame |
|---|---|
| L1 | s01f01 – s01f06 |
| L2 | s01f07 – s01f12 |
| L3 | s01f13 – s01f18 |

Tất cả snapshot phải sử dụng đúng frame thuộc lane được phân công.

## 3. Quy tắc annotation cuboid

### 3.1. Hình dạng cuboid

- Cuboid phải biểu diễn đối tượng mục tiêu trong không gian 3D.
- Các kích thước phải hợp lệ và có giá trị hữu hạn.
- Không để cuboid có kích thước bằng 0 hoặc âm.
- Hướng cuboid phải phù hợp với hướng của đối tượng.
- Không tự ý thay đổi nhãn đối tượng nếu không có căn cứ.

### 3.2. Kiểm tra đáy cuboid — R_DAY

Mã lỗi liên quan: E2.

- Kiểm tra vị trí đáy cuboid so với phần đáy của đối tượng.
- Không đặt đáy quá cao khiến phần dưới đối tượng nằm ngoài hộp.
- Không đặt đáy quá thấp khiến cuboid bao gồm quá nhiều mặt nền.
- Kiểm tra trên BEV và dữ liệu point cloud trước khi kết luận.

### 3.3. Kiểm tra kích thước — R_SIZE

Mã lỗi liên quan: E3.

- Kiểm tra length, width và height.
- Các giá trị phải hữu hạn và dương.
- Kích thước phải phù hợp với hình dạng và phạm vi đối tượng.
- Không chỉnh kích thước chỉ để loại bỏ cờ tự động nếu chưa xác minh bằng dữ liệu.

### 3.4. Kiểm tra số điểm — R_PTS

Mã lỗi liên quan: E6.

- Kiểm tra số điểm LiDAR nằm trong cuboid.
- Xác minh trường hợp hộp không có hoặc có quá ít điểm.
- Xem xét ảnh hưởng của khoảng cách, vật cản và hiện tượng che khuất.
- Không tự động kết luận cuboid sai chỉ dựa trên số điểm.

**Lưu ý:** Ngưỡng cụ thể của từng luật phải theo cấu hình `checks.py` và quy định chính thức của lab. Không tự đặt ngưỡng mới khi chưa được nhóm hoặc Coach xác nhận.

## 4. Quy trình QC

1. Chạy `checks.py` trên snapshot vừa lưu.
2. Ghi nhận tổng số cờ.
3. Mở đúng snapshot tương ứng để kiểm tra các cờ.
4. Phân loại:
   - Cờ xác nhận là lỗi.
   - Cờ nhầm.
   - Cờ chưa đủ bằng chứng.
5. Ghi nhận lỗi và hành động xử lý vào audit.
6. Nếu giữ lại một cờ, phải ghi rõ lý do.

Không coi tất cả cờ từ script là lỗi annotation thực tế.

## 5. Quy trình Round 2

Round 2 giữ nguyên tác giả và frame, đồng thời đổi vị trí K1/K2.

| Lane | T | K1 | K2 |
|---|---|---|---|
| L1 | TA | TC | TB |
| L2 | TB | TA | TC |
| L3 | TC | TB | TA |

Quy trình thực hiện:

1. T tiếp tục từ kết quả cuối Round 1.
2. Chỉ áp dụng những đề xuất CR đã được duyệt.
3. Lưu snapshot `_T`.
4. Chạy kiểm tra QC và ghi số cờ, số cờ đã xử lý, lý do giữ lại.
5. Chuyển cho K1 kiểm tra và lưu `_K1`.
6. Chuyển cho K2 kiểm tra và lưu `_K2`.

Các snapshot phải được lưu theo đúng tên:

- `r2_L<n>_T.csv`
- `r2_L<n>_K1.csv`
- `r2_L<n>_K2.csv`

## 6. Audit và đánh giá

Sử dụng `audit_log_r2.csv` để ghi nhận các lỗi được xác minh trong Round 2.

Mỗi bản ghi cần có:

- Lane và frame.
- Box ID.
- Class.
- Tác giả và người kiểm tra.
- Lượt kiểm tra.
- Mã lỗi và mức độ.
- Trạng thái sửa lỗi.
- Nguồn lỗi.
- Ghi chú.
- Trạng thái script có phát hiện lỗi hay không.

Đánh giá Round 2 bằng `script_eval.py` với:

- `--round 2`
- `--schedule ket-qua/schedule_r2.csv`

Khi so sánh Round 1 và Round 2 phải giữ nguyên định nghĩa chỉ số, đơn vị và cơ sở so sánh.

## 7. Quy tắc bàn giao

Trước khi bàn giao:

- Kiểm tra đủ snapshot của cả ba lane.
- Kiểm tra frame và box ID.
- Kiểm tra audit log.
- Chốt guideline v1.
- Lấy mẫu QC từ đúng bộ snapshot cuối.
- Ghi lại các frame đã kiểm tra.
- Lưu quyết định nghiệm thu trong `decision.md`.

## 8. Trạng thái phê duyệt

| Nội dung | Trạng thái |
|---|---|
| Phạm vi 18 frame | Đã xác định |
| Quy tắc R_DAY | Dự thảo |
| Quy tắc R_SIZE | Dự thảo |
| Quy tắc R_PTS | Dự thảo |
| CR Round 2 | Chờ duyệt |
| Guideline v1 | Chờ nhóm xác nhận |
| Coach nghiệm thu | Chưa thực hiện |

---

**Ghi chú:** Đây là bản dự thảo phục vụ thực hành. Chỉ chuyển trạng thái thành guideline v1 chính thức sau khi nhóm thống nhất và xác nhận các quy tắc với tài liệu lab.