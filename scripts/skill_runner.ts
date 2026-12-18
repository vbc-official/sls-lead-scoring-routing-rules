import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "184",
  "slug": "sls-lead-scoring-routing-rules",
  "title": "Thiết lập bộ quy tắc chấm điểm Lead (Lead Scoring) và chia số tự động",
  "description": "Xây dựng mô hình chấm điểm Lead (Lead Scoring) kết hợp mức độ phù hợp (Fit) và mức độ quan tâm (Intent/Engagement) để phân loại MQL/SQL chính xác, kèm quy tắc phân bổ Lead (Lead Routing) công bằng và tối ưu tốc độ phản hồi.",
  "category": "Bán hàng B2B/B2C, CRM & Chăm sóc Khách hàng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Tiêu chí ICP của doanh nghiệp",
      "detail": "Các thuộc tính hồ sơ quan trọng: chức danh, quy mô công ty, ngành nghề, ngân sách dự kiến."
    },
    {
      "field": "Các điểm chạm tương tác số",
      "detail": "Hành vi trên web/app: xem trang giá, tải tài liệu, tham dự webinar, điền form tư vấn, mở email."
    },
    {
      "field": "Cơ cấu đội ngũ Sales",
      "detail": "Số lượng SDR/Sales, phân chia theo khu vực địa lý, ngành hàng, ngôn ngữ hoặc cấp bậc kinh nghiệm."
    },
    {
      "field": "Công cụ CRM/Marketing Automation",
      "detail": "Hệ thống đang dùng để lưu trữ và kích hoạt luồng chia số tự động."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Xác định bộ tiêu chí và trọng số Chấm điểm Hồ sơ (Fit Score)",
      "actions": [
        "Gán điểm cộng cho các thuộc tính khớp ICP (ví dụ: Đúng chức danh duyệt chi +20, Quy mô công ty mục tiêu +15, Đúng ngành ưu tiên +10).",
        "Gán điểm trừ cho các dấu hiệu không phù hợp (ví dụ: Email cá nhân gmail/yahoo cho sản phẩm B2B lớn -10, Sinh viên/Đối thủ tìm hiểu -50)."
      ]
    },
    {
      "stepTitle": "Thiết lập bảng điểm Hành vi quan tâm (Intent Score) và Suy giảm điểm",
      "actions": [
        "Phân tầng điểm hành vi: Hành vi ý định cao (điền form yêu cầu báo giá/demo +40, xem trang bảng giá >= 2 lần +20) và hành vi tìm hiểu (tải ebook +10, mở email +3).",
        "Cài đặt quy tắc trừ điểm theo thời gian (Score Decay): giảm 25% điểm hành vi nếu khách không có tương tác mới trong 30 ngày."
      ]
    },
    {
      "stepTitle": "Định nghĩa ngưỡng MQL, SQL và SLA bàn giao",
      "actions": [
        "Quy định ngưỡng điểm chuyển từ Lead thường sang MQL (ví dụ: >= 50 điểm hoặc có hành vi yêu cầu tư vấn trực tiếp).",
        "Thống nhất SLA tiếp nhận: Sales phải liên hệ lần đầu trong vòng <= 5-15 phút với Hot Lead (Fast-track) và <= 4 giờ với MQL thường."
      ]
    },
    {
      "stepTitle": "Thiết kế quy tắc chia số (Lead Routing Rules)",
      "actions": [
        "Chọn cơ chế chia phù hợp: Chia theo vùng/ngành cho B2B lớn; chia xoay vòng (Round Robin) cho Inbound Lead phổ thông.",
        "Thiết lập cơ chế thu hồi tự động (Lead Clawback/Re-routing): Nếu Sales không xác nhận hoặc không gọi trong 15-30 phút đối với Hot Lead, hệ thống tự chuyển cho người khác đang trực."
      ]
    },
    {
      "stepTitle": "Kiểm thử (Backtest) và hiệu chỉnh định kỳ hàng quý",
      "actions": [
        "Chạy thử bộ điểm trên 100 Lead lịch sử để kiểm tra xem nhóm điểm cao có thực sự trùng với nhóm đã chốt hợp đồng hay không.",
        "Họp đối soát Sales - Marketing hàng tháng để tinh chỉnh trọng số điểm."
      ]
    }
  ],
  "rules": [
    "Tổng điểm Lead (Total Score) = Fit Score (tối đa 50 điểm) + Intent Score (tối đa 50 điểm) - Điểm trừ/Decay.",
    "Phân loại ma trận 4 ô: Fit cao + Intent cao (Hot SQL - gọi ngay trong 5 phút); Fit cao + Intent thấp (MQL - SDR nuôi dưỡng); Fit thấp + Intent cao (Bán gói tự phục vụ); Fit thấp + Intent thấp (Loại trừ).",
    "Quy tắc Fast-track: Bất kỳ Lead nào chủ động điền form 'Yêu cầu báo giá/Demo' và có thông tin hợp lệ đều được đẩy thẳng tới Sales bỏ qua bước chờ tích điểm."
  ],
  "pitfalls": [
    "Cộng điểm quá cao cho các hành vi thụ động (mở email, đọc blog) khiến một sinh viên đọc nhiều bài viết cũng bị đẩy sang Sales thành 'Hot Lead'.",
    "Chia số xoay vòng mà không kiểm tra lịch nghỉ phép/ca trực, dẫn đến Lead nóng rơi vào nhân viên đang nghỉ làm.",
    "Không có cơ chế thu hồi số khi Sales bỏ quên Lead, gây lãng phí nghiêm trọng ngân sách Marketing."
  ],
  "checklist": [
    "Bảng quy tắc chấm điểm Lead 2 chiều (Fit Score, Intent Score, Negative Score, Decay Rule).",
    "Ma trận phân loại ngưỡng MQL / SQL và quy trình xử lý Fast-track.",
    "Sơ đồ luồng chia số tự động (Routing Logic) kèm cơ chế thu hồi khi quá hạn SLA.",
    "Tài liệu SLA cam kết hai chiều giữa Marketing và Sales (Smarketing SLA)."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
