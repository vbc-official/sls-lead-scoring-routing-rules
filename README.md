# Thiết lập bộ quy tắc chấm điểm Lead (Lead Scoring) và chia số tự động

> **Nhóm chuyên môn:** Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng | **Kho độc lập:** `vbc-official/sls-lead-scoring-routing-rules` | **Giấy phép:** MIT

Xây dựng mô hình chấm điểm Lead (Lead Scoring) kết hợp mức độ phù hợp (Fit) và mức độ quan tâm (Intent/Engagement) để phân loại MQL/SQL chính xác, kèm quy tắc phân bổ Lead (Lead Routing) công bằng và tối ưu tốc độ phản hồi.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thiết lập bộ quy tắc chấm điểm Lead (Lead Scoring) và chia số tự động** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Marketing mang về nhiều Lead nhưng đội Sales phàn nàn chất lượng kém, tốn công gọi các Lead chưa sẵn sàng mua.
- Lead nóng (đăng ký tư vấn, yêu cầu báo giá) bị xử lý chậm trễ hoặc phân bổ không công bằng giữa các nhân viên Sales.
- Cần tự động hóa quy trình chuyển giao Lead giữa Marketing và Sales (SLA MQL -> SQL) trên hệ thống CRM/CDP.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `sls-lead-scoring-routing-rules` để thực hiện: Thiết lập bộ quy tắc chấm điểm Lead (Lead Scoring) và chia số tự động."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thiết lập bộ quy tắc chấm điểm Lead (Lead Scoring) và chia số tự động."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thiết lập bộ quy tắc chấm điểm Lead (Lead Scoring) và chia số tự động."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Mô hình chấm điểm Lead 2 chiều: Explicit Score (hồ sơ nhân khẩu học/doanh nghiệp khớp ICP) + Implicit Score (hành vi tương tác số).
- Cơ chế phân bổ Lead (Lead Routing): Round Robin (xoay vòng đều), Weighted Round Robin (theo năng lực/KPI), Territory/Industry-based (theo vùng/ngành).
- Khái niệm Lead Decay (suy giảm điểm theo thời gian nếu khách ngừng tương tác) và SLA tốc độ tiếp nhận Lead.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Tiêu chí ICP của doanh nghiệp** | Các thuộc tính hồ sơ quan trọng: chức danh, quy mô công ty, ngành nghề, ngân sách dự kiến. |
| **Các điểm chạm tương tác số** | Hành vi trên web/app: xem trang giá, tải tài liệu, tham dự webinar, điền form tư vấn, mở email. |
| **Cơ cấu đội ngũ Sales** | Số lượng SDR/Sales, phân chia theo khu vực địa lý, ngành hàng, ngôn ngữ hoặc cấp bậc kinh nghiệm. |
| **Công cụ CRM/Marketing Automation** | Hệ thống đang dùng để lưu trữ và kích hoạt luồng chia số tự động. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Tiêu chí ICP của doanh nghiệp": "<Các thuộc tính hồ sơ quan trọng: chức danh, quy >",
  "Các điểm chạm tương tác số": "<Hành vi trên web/app: xem trang giá, tải tài liệ>",
  "Cơ cấu đội ngũ Sales": "<Số lượng SDR/Sales, phân chia theo khu vực địa l>",
  "Công cụ CRM/Marketing Automation": "<Hệ thống đang dùng để lưu trữ và kích hoạt luồng>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Xác định bộ tiêu chí và trọng số Chấm điểm Hồ sơ (Fit Score)
  - Gán điểm cộng cho các thuộc tính khớp ICP (ví dụ: Đúng chức danh duyệt chi +20, Quy mô công ty mục tiêu +15, Đúng ngành ưu tiên +10).
  - Gán điểm trừ cho các dấu hiệu không phù hợp (ví dụ: Email cá nhân gmail/yahoo cho sản phẩm B2B lớn -10, Sinh viên/Đối thủ tìm hiểu -50).

### Bước 2: Thiết lập bảng điểm Hành vi quan tâm (Intent Score) và Suy giảm điểm
  - Phân tầng điểm hành vi: Hành vi ý định cao (điền form yêu cầu báo giá/demo +40, xem trang bảng giá >= 2 lần +20) và hành vi tìm hiểu (tải ebook +10, mở email +3).
  - Cài đặt quy tắc trừ điểm theo thời gian (Score Decay): giảm 25% điểm hành vi nếu khách không có tương tác mới trong 30 ngày.

### Bước 3: Định nghĩa ngưỡng MQL, SQL và SLA bàn giao
  - Quy định ngưỡng điểm chuyển từ Lead thường sang MQL (ví dụ: >= 50 điểm hoặc có hành vi yêu cầu tư vấn trực tiếp).
  - Thống nhất SLA tiếp nhận: Sales phải liên hệ lần đầu trong vòng <= 5-15 phút với Hot Lead (Fast-track) và <= 4 giờ với MQL thường.

### Bước 4: Thiết kế quy tắc chia số (Lead Routing Rules)
  - Chọn cơ chế chia phù hợp: Chia theo vùng/ngành cho B2B lớn; chia xoay vòng (Round Robin) cho Inbound Lead phổ thông.
  - Thiết lập cơ chế thu hồi tự động (Lead Clawback/Re-routing): Nếu Sales không xác nhận hoặc không gọi trong 15-30 phút đối với Hot Lead, hệ thống tự chuyển cho người khác đang trực.

### Bước 5: Kiểm thử (Backtest) và hiệu chỉnh định kỳ hàng quý
  - Chạy thử bộ điểm trên 100 Lead lịch sử để kiểm tra xem nhóm điểm cao có thực sự trùng với nhóm đã chốt hợp đồng hay không.
  - Họp đối soát Sales - Marketing hàng tháng để tinh chỉnh trọng số điểm.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tổng điểm Lead (Total Score) = Fit Score (tối đa 50 điểm) + Intent Score (tối đa 50 điểm) - Điểm trừ/Decay.
- Phân loại ma trận 4 ô: Fit cao + Intent cao (Hot SQL - gọi ngay trong 5 phút); Fit cao + Intent thấp (MQL - SDR nuôi dưỡng); Fit thấp + Intent cao (Bán gói tự phục vụ); Fit thấp + Intent thấp (Loại trừ).
- Quy tắc Fast-track: Bất kỳ Lead nào chủ động điền form 'Yêu cầu báo giá/Demo' và có thông tin hợp lệ đều được đẩy thẳng tới Sales bỏ qua bước chờ tích điểm.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Cộng điểm quá cao cho các hành vi thụ động (mở email, đọc blog) khiến một sinh viên đọc nhiều bài viết cũng bị đẩy sang Sales thành 'Hot Lead'.
- [!] Chia số xoay vòng mà không kiểm tra lịch nghỉ phép/ca trực, dẫn đến Lead nóng rơi vào nhân viên đang nghỉ làm.
- [!] Không có cơ chế thu hồi số khi Sales bỏ quên Lead, gây lãng phí nghiêm trọng ngân sách Marketing.

### Checklist đầu ra bắt buộc
- [ ] Bảng quy tắc chấm điểm Lead 2 chiều (Fit Score, Intent Score, Negative Score, Decay Rule).
- [ ] Ma trận phân loại ngưỡng MQL / SQL và quy trình xử lý Fast-track.
- [ ] Sơ đồ luồng chia số tự động (Routing Logic) kèm cơ chế thu hồi khi quá hạn SLA.
- [ ] Tài liệu SLA cam kết hai chiều giữa Marketing và Sales (Smarketing SLA).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/sls-lead-scoring-routing-rules.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\sls-lead-scoring-routing-rules` (Windows) hoặc `~/.gemini/config/plugins/sls-lead-scoring-routing-rules` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/sls-lead-scoring-routing-rules/` vào `.agents/skills/sls-lead-scoring-routing-rules` hoặc `.claude/skills/sls-lead-scoring-routing-rules`.

### Cấu trúc tệp trong Repository
```text
sls-lead-scoring-routing-rules/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/sls-lead-scoring-routing-rules/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
