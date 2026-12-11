# GOLD COMPARISON REPORT
## Day 24 — CuboidChain

## 1. Mục tiêu

Báo cáo đánh giá mức độ tương đồng giữa kết quả annotation của nhóm
và dữ liệu Gold do Coach cung cấp.

Các mục tiêu:

- Đánh giá chất lượng cuboid của nhóm.
- Xác định các lỗi còn tồn tại sau Round 2.
- Kiểm tra tính nhất quán giữa annotation và Gold.
- Đề xuất hướng cải thiện chất lượng dữ liệu.

## 2. Phạm vi đối chiếu

Dự án gồm 3 lane và 18 frame:

| Lane | Frame |
|---|---|
| L1 | s01f01 - s01f06 |
| L2 | s01f07 - s01f12 |
| L3 | s01f13 - s01f18 |

Nguồn dữ liệu dự kiến:

- Snapshot nhóm: `ket-qua/snapshots/r2_L<n>_K2.csv`
- Gold: dữ liệu do Coach cung cấp.
- Guideline: `ket-qua/guideline_v1.md`

Việc so sánh phải sử dụng cùng frame, cùng phạm vi đối tượng
và cùng quy tắc đánh giá.

## 3. Phương pháp đánh giá

Các nội dung được sử dụng để đối chiếu:

### 3.1. Class agreement

Kiểm tra class của cuboid giữa nhóm và Gold.

### 3.2. Geometry agreement

Đánh giá sự khác biệt về:

- Tọa độ tâm cuboid.
- Chiều dài, chiều rộng và chiều cao.
- Góc quay.
- Vị trí và hướng của cuboid.

### 3.3. Object matching

Ghép cuboid của nhóm với cuboid Gold tương ứng.

Không ghép chỉ dựa trên ID nếu ID giữa hai nguồn dữ liệu không
được đảm bảo giống nhau.

### 3.4. Error analysis

Phân loại các trường hợp:

- Sai class.
- Sai vị trí.
- Sai kích thước.
- Sai góc quay.
- Thiếu cuboid.
- Thừa cuboid.
- Không đủ bằng chứng để kết luận.

## 4. Kết quả đối chiếu

| Chỉ số | Kết quả |
|---|---|
| Tổng frame đối chiếu | Chưa xác định |
| Tổng cuboid Gold | Chưa xác định |
| Tổng cuboid của nhóm | Chưa xác định |
| Cuboid ghép thành công | Chưa xác định |
| Sai class | Chưa xác định |
| Sai geometry | Chưa xác định |
| False positive | Chưa xác định |
| False negative | Chưa xác định |

Các chỉ số được để trống cho đến khi có kết quả so sánh thực tế.

## 5. Phân tích sai lệch

Các nhóm lỗi cần tập trung phân tích:

| Nhóm lỗi | Nội dung kiểm tra | Hướng xử lý |
|---|---|---|
| Class | Nhãn không thống nhất | Đối chiếu guideline |
| Position | Tâm cuboid lệch | Kiểm tra point cloud |
| Size | Kích thước không phù hợp | Kiểm tra lại kích thước |
| Rotation | Hướng cuboid sai | Kiểm tra góc quay |
| Missing | Thiếu đối tượng | Kiểm tra frame |
| Extra | Cuboid thừa | Xác minh đối tượng |

## 6. Liên hệ với kết quả Script Evaluation

Round 1 ghi nhận ba nhóm cảnh báo chính:

- E2 — R_DAY
- E3 — R_SIZE
- E6 — R_PTS

Các cảnh báo này được dùng để hỗ trợ lựa chọn đối tượng cần xem xét
khi phân tích sai lệch với Gold.

Không mặc định cảnh báo của script là lỗi được Gold xác nhận.

## 7. Hạn chế

- Chưa có dữ liệu Gold/Coach để tính toán chỉ số thực tế.
- Chưa có kết quả ghép cuboid giữa nhóm và Gold.
- Chưa thể tính tỷ lệ agreement hoặc geometry error.
- Chưa thể kết luận mức độ cải thiện giữa Round 1 và Round 2.

## 8. Kết luận

Gold comparison là bước quan trọng để đánh giá chất lượng annotation
một cách độc lập.

Hiện tại báo cáo đã xác định phạm vi, phương pháp và các nhóm lỗi
cần đối chiếu. Kết quả định lượng sẽ được cập nhật sau khi có snapshot
Round 2 và dữ liệu Gold tương ứng.

**Trạng thái: PENDING — Chờ dữ liệu Gold/Coach.**