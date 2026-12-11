# SCRIPT EVALUATION REPORT
## Day 24 — CuboidChain

## 1. Mục tiêu

Báo cáo đánh giá khả năng phát hiện lỗi annotation của bộ rule kiểm tra
cuboid trong dự án Day 24.

Các mục tiêu chính:

- Phát hiện cuboid có dấu hiệu bất thường.
- Đối chiếu cảnh báo từ script với audit log của người kiểm tra.
- Đánh giá mức độ hữu ích của từng rule.
- Xác định các cảnh báo cần kiểm tra trực quan.
- Làm cơ sở cải thiện chất lượng annotation ở Round 2.

## 2. Phạm vi dữ liệu

Dự án gồm 3 lane:

| Lane | Phạm vi frame |
|---|---|
| L1 | s01f01 - s01f06 |
| L2 | s01f07 - s01f12 |
| L3 | s01f13 - s01f18 |

Các snapshot Round 1 được sử dụng:

- r1_L1_T.csv
- r1_L1_K1.csv
- r1_L2_T.csv
- r1_L2_K1.csv
- r1_L3_T.csv
- r1_L3_K1.csv

Các file này được dùng để đánh giá cảnh báo trên các lượt kiểm tra
theo lịch phân công Round 1.

## 3. Các rule được đánh giá

| Rule | Mã lỗi | Nội dung đánh giá |
|---|---|---|
| R_DAY | E2 | Kiểm tra điều kiện hình học/vị trí theo rule |
| R_SIZE | E3 | Kiểm tra kích thước cuboid |
| R_PTS | E6 | Kiểm tra số lượng điểm trong cuboid |

Các rule được sử dụng để tạo danh sách cảnh báo cần kiểm tra.
Cảnh báo tự động không mặc nhiên được xem là lỗi thật.

## 4. Kết quả quan sát Round 1

Qua dữ liệu flags_eval_r1.csv đã kiểm tra:

- E2 xuất hiện ở cả ba lane và là nhóm cảnh báo nổi bật.
- E3 xuất hiện rải rác ở các frame thuộc L1, L2 và L3.
- E6 xuất hiện ở một số cuboid thuộc L1, L2 và L3.
- Các dòng dữ liệu được cung cấp có khop_audit = 0.

Điều này cho thấy các cảnh báo chưa được ghép với bản ghi audit
tương ứng tại thời điểm đánh giá.

Không thể kết luận toàn bộ cảnh báo là false positive chỉ dựa trên
khop_audit = 0. Cần mở snapshot tương ứng và kiểm tra trực quan
từng cuboid trước khi phân loại.

## 5. Đánh giá từng nhóm rule

### 5.1. R_DAY — E2

E2 xuất hiện với tần suất đáng chú ý trong dữ liệu Round 1.

Cần kiểm tra:

- Vị trí cuboid trên frame.
- Quan hệ giữa cuboid và đối tượng thực tế.
- Tính nhất quán giữa các frame liên tiếp.

Đề xuất: tiếp tục sử dụng rule và kiểm tra các cảnh báo đại diện
trước khi thay đổi điều kiện phát hiện.

### 5.2. R_SIZE — E3

E3 xuất hiện ở một số cuboid thuộc cả ba lane.

Cần kiểm tra:

- Kích thước cuboid có phù hợp với đối tượng không.
- Cuboid có bị quá lớn hoặc quá nhỏ không.
- Có trường hợp đối tượng bị che khuất ảnh hưởng đến kích thước không.

Đề xuất: giữ rule để hỗ trợ phát hiện bất thường về kích thước.

### 5.3. R_PTS — E6

E6 xuất hiện ở một số cuboid trong dữ liệu Round 1.

Cần kiểm tra:

- Số lượng điểm nằm trong cuboid.
- Mức độ đầy đủ của point cloud.
- Ảnh hưởng của khoảng cách và hiện tượng che khuất.

Đề xuất: sử dụng cảnh báo như tín hiệu hỗ trợ QC, không tự động
kết luận cuboid sai.

## 6. Hạn chế

- Chưa xác minh trực quan toàn bộ cảnh báo.
- Các dòng có khop_audit = 0 chưa được đối chiếu với audit tương ứng.
- Chưa có kết quả đánh giá hoàn chỉnh của Round 2.
- Chưa đủ dữ liệu để kết luận precision và recall của từng rule.
- Chưa có kết quả đối chiếu với Gold/Coach.

Các chỉ số chưa có dữ liệu phải được giữ là N/A hoặc null,
không tự điền bằng 0.

## 7. Kế hoạch Round 2

Round 2 tiếp tục sử dụng ba lane L1, L2 và L3.

Các công việc:

1. Giữ nguyên phạm vi frame của từng lane.
2. Thực hiện kiểm tra theo schedule_r2.csv.
3. Chỉ sửa các lỗi đã được xác nhận hoặc CR đã được duyệt.
4. Chạy lại checks.py trên snapshot sau khi chỉnh sửa.
5. Ghi nhận cảnh báo còn tồn tại.
6. Đối chiếu audit log và kết quả script.
7. So sánh kết quả Round 1 và Round 2 bằng cùng định nghĩa metric.

## 8. Kết luận

Bộ rule hiện tại đã tạo được cảnh báo trên nhiều frame và nhiều lane,
hỗ trợ nhóm xác định các cuboid cần kiểm tra.

Tuy nhiên, do dữ liệu hiện tại chưa ghép được cảnh báo với audit log,
chưa thể kết luận chính xác tỷ lệ phát hiện đúng hoặc tỷ lệ cảnh báo sai.

Cần hoàn thành kiểm tra trực quan và đánh giá Round 2 trước khi
đưa ra kết luận cuối cùng về hiệu quả của bộ rule.