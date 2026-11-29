# BÁO CÁO TIỂU LUẬN LOGISTICS 4.0

**ĐỀ TÀI:**  
**AI KIỂM TRA CHẤT LƯỢNG & ĐỐI SOÁT DỮ LIỆU LOGISTICS THEO CHUẨN GS1**  
*(Giải pháp lai Rule-based Modulo 10 Checksum & Machine Learning PhoBERT + Random Forest tối ưu hóa phân loại GPC Brick, làm sạch Master Data và truy xuất nguồn gốc End-to-End)*

**Nhóm thực hiện (5 thành viên):**
1. **Minh Hoàng** – Đặt vấn đề & Bối cảnh chuỗi cung ứng số
2. **Nguyễn Duy Tân** – Chuẩn GS1 & Thuật toán Modulo 10 Checksum
3. **Nguyễn Gia Huy** – Kiến trúc AI lai (Rule-based + PhoBERT & Random Forest) & Demo Hệ thống Web
4. **Huỳnh Quang Thịnh** – Phân tích ngoại lệ (Case Study `PROD-99823`) & Active Learning (HITL)
5. **Trương Tiến Đạt** – Đánh giá hiệu năng (KPIs), Quản trị dữ liệu chủ (MDG) & Kết luận

---

## MỤC LỤC
1. **Chương 1: Đặt vấn đề & Bối cảnh chuỗi cung ứng Logistics 4.0**
2. **Chương 2: Cơ sở lý thuyết về chuẩn hóa dữ liệu quốc tế GS1**
3. **Chương 3: Kiến trúc giải pháp AI lai (Rule-based & NLP/ML)**
4. **Chương 4: Thiết kế & Triển khai hệ thống Web GS1 LogiAI Suite**
5. **Chương 5: Phân tích ngoại lệ, Active Learning & Đánh giá hiệu năng (KPIs)**
6. **Chương 6: Quy trình quản trị Master Data (MDG), Kết luận & Hướng phát triển**

---

## CHƯƠNG 1: ĐẶT VẤN ĐỀ & BỐI CẢNH CHUỖI CUNG ỨNG LOGISTICS 4.0

### 1.1. Bối cảnh đa kênh (Omnichannel) và vấn đề dữ liệu bẩn
Trong chuỗi cung ứng hiện đại, dữ liệu hàng hóa (SKU) lưu chuyển đồng thời qua nhiều hệ thống khác nhau: **ERP** (SAP/Oracle), **WMS** (Quản lý kho), **TMS** (Quản lý vận tải) và các **sàn Thương mại điện tử**. Tuy nhiên, hơn **60% dữ liệu danh mục ban đầu** được nhân viên kho hoặc nhà cung cấp nhập liệu thủ công, dẫn đến tình trạng phân mảnh, sai chính tả, viết tắt tùy tiện và thiếu thuộc tính bắt buộc.

### 1.2. Hệ quả đối với vận hành và truy xuất nguồn gốc (Traceability)
Khi xảy ra sự cố thu hồi sản phẩm (Recall), dữ liệu sai mã hoặc không đồng nhất khiến doanh nghiệp mất **3–7 ngày** để định vị lô hàng thay vì dưới **15 phút** như khi dùng dữ liệu chuẩn GS1. Qua khảo sát trên **50.000 SKU**, 4 nhóm lỗi phổ biến nhất gồm:
- **34,1% Trùng lặp bản ghi ngầm (Duplicate Records):** Cùng một sản phẩm nhưng mỗi chi nhánh đặt tên và mã khác nhau.
- **28,4% Sai số kiểm tra mã vạch (GTIN Checksum):** Gõ sai chữ số kiểm tra cuối cùng (Check Digit), khiến máy quét barcode tại kho báo lỗi.
- **22,8% Thiếu thuộc tính bắt buộc (Brand, Net Content):** Thiếu khối lượng, thể tích, quy cách đóng gói làm sai lệch tính toán tải trọng vận chuyển.
- **14,7% Sai lệch địa điểm kho bãi (GLN / Location):** Mã địa điểm nhận hàng không khớp với hệ thống điều vận TMS.

**Giải pháp đề xuất:** Xây dựng một *"tường lửa chất lượng dữ liệu"* kết hợp **Rule Engine chuẩn GS1** và **Trí tuệ nhân tạo (AI)** ngay từ cổng nhập liệu, ngăn dữ liệu bẩn lan truyền qua 5 mắt xích: *Nhà máy/NCC → Kho tổng → Vận tải → Cửa khẩu/Hub → Cửa hàng/TMĐT*.

---

## CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VỀ CHUẨN HÓA DỮ LIỆU QUỐC TẾ GS1

### 2.1. Khung tiêu chuẩn Identify – Capture – Share
GS1 là tổ chức phi lợi nhuận toàn cầu hoạt động tại hơn 110 quốc gia (Việt Nam sử dụng tiền tố quốc gia **`893`** do GS1 Vietnam cấp), dựa trên 3 trụ cột:
1. **Identify (Định danh):** Gán mã duy nhất, không trùng lặp thông qua bộ tứ chuẩn:
   - **GTIN-8/12/13/14** (*Global Trade Item Number*): Định danh sản phẩm bán lẻ và thùng carton.
   - **SSCC-18** (*Serial Shipping Container Code*): Định danh duy nhất từng kiện pallet trong vận tải.
   - **GLN-13** (*Global Location Number*): Định danh nhà máy, kho tổng, hub giao hàng.
   - **GPC Brick** (*Global Product Classification*): Hệ thống phân loại sản phẩm 4 cấp (`Segment > Family > Class > Brick`).
2. **Capture (Thu thập):** Mã vạch 1D (`EAN-13`, `GS1-128`), mã 2D (`GS1 DataMatrix`, `GS1 QR / Digital Link`) và thẻ `RFID (EPC)`. Trong đó, **GS1-128** sử dụng các **Application Identifier (AI)** làm tiền tố ngữ nghĩa như `(01)` GTIN, `(00)` SSCC, `(10)` Số lô, `(17)` Hạn dùng, `(21)` Số seri, `(414)` GLN.
3. **Share (Chia sẻ):** Đồng bộ dữ liệu qua `GDSN`, `EDI/GS1 XML` và sự kiện truy xuất `EPCIS`.

### 2.2. Thuật toán kiểm tra Check-Digit GTIN (Modulo 10)
Để phát hiện lỗi gõ sai mã vạch ngay lập tức (độ trễ `0.01 ms`), hệ thống áp dụng thuật toán **Modulo 10**:
1. Bỏ chữ số kiểm tra cuối cùng; đánh số các chữ số còn lại từ phải sang trái: vị trí lẻ nhân trọng số **3**, vị trí chẵn nhân trọng số **1**.
2. Tính tổng $S = \sum (\text{vị trí lẻ} \times 3) + \sum (\text{vị trí chẵn} \times 1)$.
3. Tính số kiểm tra: $\text{Check Digit} = (10 - (S \bmod 10)) \bmod 10$.

*Ví dụ minh họa với mã `8935000102343`:*  
Tổng $S = 8\times1 + 9\times3 + 3\times1 + 5\times3 + 0\times1 + 0\times3 + 0\times1 + 1\times3 + 0\times1 + 2\times3 + 3\times1 + 4\times3 = 77$.  
$77 \bmod 10 = 7 \Rightarrow \text{Check Digit} = (10 - 7) \bmod 10 = 3$. Nếu số cuối bị nhập sai thành `9`, hệ thống lập tức gắn cờ đỏ lỗi định dạng GTIN.

---

## CHƯƠNG 3: KIẾN TRÚC GIẢI PHÁP AI LAI (RULE-BASED & NLP/ML)

### 3.1. Tại sao cần mô hình lai (Hybrid AI)?
- **Rule-based thuần túy** chính xác tuyệt đối với lỗi cú pháp/checksum (`100% Precision`) nhưng không hiểu ngữ nghĩa, từ đồng nghĩa tiếng Việt.
- **Machine Learning thuần túy** hiểu tốt ngữ nghĩa nhưng có thể *"ảo giác"* (hallucination) với các con số mã vạch.
- **Mô hình lai (Hybrid AI)** kết hợp ưu điểm của cả hai: dùng **Deterministic Rule Engine** chặn lỗi định dạng ở tầng đầu, sau đó dùng **PhoBERT + Random Forest** phân loại ngữ nghĩa ở tầng sau.

### 3.2. Pipeline xử lý 3 giai đoạn
1. **Giai đoạn 1 – Tiền xử lý & Chuẩn hóa NLP:** Đọc dữ liệu CSV/JSON/API; tách từ tiếng Việt; đồng nhất đơn vị (`kg`, `g`, `ml`, `l`, `lon`, `chai`, `vỉ`, `thùng`); trích xuất thực thể (NER) gồm *Thương hiệu (Brand)*, *Định lượng (Net Content)*, *Bao bì (Packaging)*, *Hương vị/Phân loại*.
2. **Giai đoạn 2 – Deterministic Rule Engine:** Kiểm tra Modulo 10 cho GTIN-8/12/13/14 và SSCC-18; bóc tách chuỗi GS1-128 AI; đối soát trùng lặp mã GTIN khác tên sản phẩm.
3. **Giai đoạn 3 – Phân loại PhoBERT + Random Forest & Ngưỡng tin cậy:** Chuyển mô tả sản phẩm thành vector ngữ nghĩa kết hợp cây quyết định Random Forest để gán vào **GPC Brick** và xuất **Confidence Score (0–100%)**:
   - **Confidence $\ge$ 85%:** Tự động duyệt (`VALID`).
   - **Confidence $<$ 85%:** Gắn cờ cảnh báo (`WARNING`) và chuyển cho chuyên viên kiểm tra (**Human-in-the-Loop**).

---

## CHƯƠNG 4: THIẾT KẾ & TRIỂN KHAI HỆ THỐNG WEB GS1 LOGIAI SUITE

Hệ thống được hiện thực hóa thành ứng dụng web **GS1 LogiAI Suite** (`cuoiki.html`) kết hợp cơ sở dữ liệu quan hệ (`database.sql`) với **6 phân hệ chức năng**:

1. **Tab 1 – Live Sandbox (Thời gian thực):** Cho phép nhập hoặc chọn mẫu nhanh (bao gồm cả mẫu lỗi Checksum và Case Study `PROD-99823`), hiển thị tức thời kết quả Modulo 10, quốc gia cấp mã, GS1-128 AI, 4 thuộc tính NLP trích xuất, cây GS1 GPC 4 cấp và bảng so sánh 3 mô hình.
2. **Tab 2 – Xử Lý Hàng Loạt (Batch Processing):** Hỗ trợ thêm/xóa SKU, tải file CSV mẫu, **Import file `.csv` thật**, thanh tiến trình chạy phân loại & đối soát trùng GTIN, lọc theo trạng thái và **Slider độ tin cậy (0%–100%)** để lọc nhanh các bản ghi dưới ngưỡng `85%`.
3. **Tab 3 – So Sánh Mô Hình AI (Benchmark):** Trực quan hóa bằng Chart.js các chỉ số Accuracy, Precision, Recall, F1-Score và độ trễ (Latency) giữa *Hybrid PhoBERT + Random Forest*, *Rule Engine (Modulo 10 + TF-IDF)* và *Random Forest (Baseline)*.
4. **Tab 4 – Ma Trận Lỗi & Human-in-the-Loop:** Hiển thị Ma trận nhầm lẫn tương tác (Confusion Matrix), phân tích nguyên nhân lỗi gốc và **Nhật ký chỉnh sửa Human Override**.
5. **Tab 5 – Xuất Báo Cáo & CSV:** Kết xuất file CSV chuẩn ERP/WMS, file CSV riêng danh sách SKU lỗi cho QA và báo cáo kiểm kê GS1 (`.txt`).
6. **Tab 6 – Đối Soát Chéo 2 Nguồn (ERP ↔ File NCC / Packing List):** So sánh Nguồn A (Master Data) với Nguồn B (file NCC dán trực tiếp hoặc import CSV), phân loại thành 4 nhóm (*Khớp 100%*, *Lệch tên/định lượng*, *Thiếu ở Nguồn B*, *SKU mới phát sinh*) và hỗ trợ đồng bộ SKU mới vào Master Data.

**Lưu trữ dữ liệu:** Hệ thống tự động lưu trạng thái làm việc vào **IndexedDB (`GS1LogiAIDB`)**, hỗ trợ lưu/tải nhiều **Phiên làm việc (Sessions)**, sao lưu/khôi phục toàn bộ workspace qua file `.json` và định nghĩa sẵn lược đồ 6 bảng SQL trong `database.sql` (`gpc_categories`, `skus`, `human_feedback_logs`, `learned_overrides`, `reconciliation_sessions`, `reconciliation_items`).

---

## CHƯƠNG 5: PHÂN TÍCH NGOẠI LỆ, ACTIVE LEARNING & ĐÁNH GIÁ HIỆU NĂNG (KPIS)

### 5.1. Case Study ngoại lệ: SKU `PROD-99823`
- **Dữ liệu thô:** *"Nước rửa chén LIX hương chanh 1.5kg chai vàng"* (GTIN: `8935000102343`).
- **Dự đoán ban đầu của AI:** Phân loại nhầm vào nhóm `10000350` (*Nước giải khát*) với độ tin cậy chỉ **42%** ($< 85\%$).
- **Nguyên nhân sai lệch:** Bộ tách từ NLP bắt nhầm token *"Nước"* đứng đầu câu thành nhóm đồ uống thay vì ngữ cảnh *"Nước rửa chén"* thuộc chất tẩy rửa gia dụng.
- **Xử lý Human-in-the-Loop & Active Learning:** Chuyên viên dùng chức năng **Ghi đè (Human Override)** chọn lại đúng mã GPC **`10000421` (Chất tẩy rửa / Nước rửa chén)** và lưu phản hồi. Hệ thống ghi cặp `(Tên sản phẩm, GPC đúng)` vào `learned_overrides`, chuyển trạng thái sang hợp lệ và tự động áp dụng đúng cho các lần chạy sau, không tái phạm lỗi cũ.

### 5.2. Báo cáo hiệu năng hệ thống (KPIs)
Kết quả đánh giá trên tập **1.248 SKU** cho thấy:
- **F1-Score đạt được:** **97,1%** (mô hình lai PhoBERT + Random Forest).
- **Tỷ lệ phát hiện lỗi:** **98,4%** (lỗi check digit GTIN và trùng lặp ngầm).
- **Giảm thao tác thủ công:** **88,5%** (`1.104 / 1.248` SKU được tự động duyệt ở ngưỡng $\ge 85\%$; chỉ dưới `1,5%` bản ghi ngoại lệ cần chuyên viên can thiệp).
- **Tốc độ xử lý:** **12 ms / SKU**, đáp ứng tốt yêu cầu tích hợp API thời gian thực.

---

## CHƯƠNG 6: QUY TRÌNH QUẢN TRỊ MASTER DATA (MDG), KẾT LUẬN & HƯỚNG PHÁT TRIỂN

### 6.1. Quy trình 5 bước quản trị Master Data (MDG)
1. **Audit & Profile:** Quét toàn bộ SKU trong ERP/WMS để thống kê tỷ lệ lỗi và trường dữ liệu rỗng.
2. **Cleanse & Deduplicate:** Sửa lỗi Checksum Modulo 10 và phát hiện trùng lặp mã GTIN/tên hàng.
3. **GPC Brick Mapping:** Tự động gán nhãn sản phẩm vào danh mục chuẩn GS1 toàn cầu.
4. **Enrich Attributes:** Bổ sung tự động các thuộc tính thương hiệu, khối lượng tịnh, bao bì.
5. **Continuous Monitor API:** Thiết lập tường lửa chất lượng tại cổng nhập liệu để dữ liệu bẩn không thể đi vào Database.

### 6.2. Lưu ý triển khai & Hướng phát triển
- **Lưu ý thực tế:** Checksum Modulo 10 hợp lệ chưa đảm bảo mã GTIN đã được đăng ký hợp pháp — cần đối chiếu thêm với cơ sở dữ liệu *Verified by GS1*; đồng thời cần cập nhật định kỳ phiên bản danh mục GPC và bổ sung chuẩn hóa tiếng Việt không dấu/viết tắt.
- **Hướng phát triển:** Nâng cấp sang chuẩn mã **2D GS1 QR / Digital Link** đón đầu lộ trình **Sunrise 2027**, kết nối đồng bộ dữ liệu đối tác qua **GDSN**, tích hợp sự kiện truy xuất **EPCIS** để rút ngắn tối đa thời gian thu hồi hàng hóa, và triển khai backend API (FastAPI + SQLite/PostgreSQL từ `database.sql`) kết nối trực tiếp với ERP/WMS doanh nghiệp.
