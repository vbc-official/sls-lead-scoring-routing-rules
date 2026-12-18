#!/usr/bin/env python3
"""Python runner and input validator for sls-lead-scoring-routing-rules."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
