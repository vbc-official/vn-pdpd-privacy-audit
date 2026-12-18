#!/usr/bin/env python3
"""Vietnam Personal Data Protection (Luat 91/2025/QH15 & Nghi dinh 356/2025/ND-CP) CLI Auditor.

Audits JSON application configs, HTML privacy policies, or source directories for:
- 11 mandatory privacy disclosures (Luat 91/2025/QH15 & ND 356/2025/ND-CP)
- Data classification rules (removal of obsolete 9-digit CMND; expansion of sensitive data)
- Dual SLA: initial response <= 2 working days, full deletion <= 20 days, no restoration
- Article 41 ND 356/2025/ND-CP 5-year SME/Startup/Micro/HKD exemption evaluation
- Consent & cookie banner compliance + OUTDATED_LAW detection (Decree 13/2023/ND-CP)
- DPIA & Cross-border data transfer readiness (A05 filing within 60 days)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

MANDATORY_DISCLOSURES: list[tuple[str, str, list[str]]] = [
    ("purpose", "Mục đích xử lý (Purpose of processing)", ["muc dich", "purpose"]),
    ("data_types", "Loại dữ liệu cá nhân (Data categories)", ["loai du lieu", "du lieu ca nhan co ban", "data_types", "data categories"]),
    ("processing_methods", "Cách thức xử lý (Processing methods)", ["cach thuc xu ly", "processing method", "ma hoa", "tls"]),
    ("third_parties", "Bên thứ ba có liên quan (Related third parties)", ["ben thu ba", "third part", "nha cung cap"]),
    ("risks_and_consequences", "Hậu quả, thiệt hại không mong muốn (Risks & consequences)", ["hau qua", "thiet hai", "rui ro", "risk", "consequence"]),
    ("retention_period", "Thời gian bắt đầu và kết thúc xử lý (Retention period)", ["thoi gian", "luu tru", "retention", "thang"]),
    ("subject_rights", "Quyền của chủ thể dữ liệu (Data subject rights)", ["quyen cua chu the", "subject right", "rut lai su dong y"]),
    ("deletion_restriction_process", "Cách thức xóa, hủy, hạn chế xử lý (SLA 02 ngày làm việc / 20 ngày)", ["han che xu ly", "deletion", "02 ngay lam viec", "20 ngay"]),
    ("controller_identity", "Thông tin bên kiểm soát / xử lý (Controller identity)", ["ben kiem soat", "ma so doanh nghiep", "controller", "tax_id"]),
    ("dpo_contact", "Thông tin DPO / Bộ phận bảo vệ dữ liệu (DPO contact)", ["dpo", "bo phan bao ve du lieu", "phu trach"]),
    ("cross_border_notice", "Chuyển dữ liệu ra nước ngoài (Cross-border transfer)", ["nuoc ngoai", "cross-border", "cross border", "singapore", "hoa ky"]),
]

TRACKER_PATTERNS: list[tuple[str, str]] = [
    ("Google Analytics 4 (GA4) / GTM", r"(googletagmanager\.com|gtag\(|google-analytics\.com)"),
    ("Meta Pixel", r"(connect\.facebook\.net|fbq\()"),
    ("TikTok Pixel", r"(analytics\.tiktok\.com|ttq\.)"),
    ("Hotjar", r"(static\.hotjar\.com|hj\()"),
    ("Mixpanel", r"(cdn\.mxpnl\.com|mixpanel\.)"),
    ("Segment", r"(cdn\.segment\.com|analytics\.load\()"),
]

OBSOLETE_CMND_PATTERNS: list[str] = [
    "cmnd",
    "chung minh nhan dan",
    "9 so",
    "9-digit",
]

MISCLASSIFIED_SENSITIVE_PATTERNS: list[str] = [
    "theo doi hanh vi",
    "behavioral",
    "lich su giao dich",
    "lich su dang nhap ngan hang",
    "tai khoan ngan hang",
    "chung khoan",
    "bao hiem",
    "vi pham phap luat",
]


def normalize_text(text: str) -> str:
    """Strip Vietnamese diacritics, lowercase, and collapse whitespace."""
    replaced = text.replace("đ", "d").replace("Đ", "D")
    nfd = unicodedata.normalize("NFD", replaced)
    ascii_ish = "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")
    return re.sub(r"\s+", " ", ascii_ish.lower()).strip()


def evaluate_article_41_exemption(app: dict[str, Any], org: dict[str, Any]) -> dict[str, Any]:
    """Evaluate 5-year SME/Startup/Micro/HKD exemption under Article 41 ND 356/2025/ND-CP."""
    is_sme_or_startup = bool(app.get("is_sme_or_startup", org.get("is_sme_or_startup", False)))
    is_processing_service = bool(app.get("is_data_processing_service", False))
    processes_sensitive = bool(app.get("processes_sensitive_data", False))
    estimated_subjects = app.get("estimated_subjects", 0) or 0

    disqualifiers: list[str] = []
    if is_processing_service:
        disqualifiers.append("Kinh doanh dịch vụ xử lý dữ liệu cá nhân")
    if processes_sensitive:
        disqualifiers.append("Có xử lý dữ liệu cá nhân nhạy cảm")
    if estimated_subjects >= 100000:
        disqualifiers.append(f"Quy mô >= 100.000 chủ thể dữ liệu ({estimated_subjects})")

    eligible = is_sme_or_startup and len(disqualifiers) == 0
    if not is_sme_or_startup:
        reason = "Không thuộc đối tượng SME/Startup/Siêu nhỏ/Hộ kinh doanh (hoặc is_sme_or_startup=false)."
    elif eligible:
        reason = "Đủ điều kiện miễn trừ 5 năm theo Điều 41 NĐ 356/2025/NĐ-CP (không kinh doanh dịch vụ xử lý dữ liệu, không xử lý dữ liệu nhạy cảm, < 100.000 chủ thể)."
    else:
        reason = "Không được miễn trừ theo Điều 41 NĐ 356/2025/NĐ-CP do: " + "; ".join(disqualifiers) + "."

    return {
        "article": "Điều 41 Nghị định 356/2025/NĐ-CP",
        "is_sme_or_startup": is_sme_or_startup,
        "is_data_processing_service": is_processing_service,
        "processes_sensitive_data": processes_sensitive,
        "estimated_subjects": estimated_subjects,
        "eligible": eligible,
        "disqualifiers": disqualifiers,
        "reason": reason,
    }


def audit_json_config(data: dict[str, Any], source: str) -> dict[str, Any]:
    """Audit a structured application privacy config JSON against Law 91/2025/QH15 & ND 356/2025/ND-CP."""
    findings: list[dict[str, str]] = []
    passed: list[str] = []

    org = data.get("organization", {})
    app = data.get("application", {})
    data_categories = data.get("data_categories", {})
    processing = data.get("processing", {})
    consent = data.get("consent", {})
    cross_border = data.get("cross_border_transfer", {})
    disclosures = data.get("privacy_policy_disclosures", {})

    # 1. 11 Mandatory Disclosures
    for key, label, _ in MANDATORY_DISCLOSURES:
        if disclosures.get(key) is True:
            passed.append(f"Đã công khai: {label}")
        else:
            findings.append({
                "severity": "HIGH",
                "article": "Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP",
                "check": f"disclosure.{key}",
                "message": f"Thiếu nội dung công khai bắt buộc: {label}",
                "remediation": f"Đặt '{key}: true' và bổ sung nội dung {label} vào chính sách bảo mật.",
            })

    # 2. Data Classification Check (ND 356/2025/ND-CP)
    basic_fields = data_categories.get("basic", []) or []
    for field in basic_fields:
        norm_field = normalize_text(str(field))
        if any(pat in norm_field for pat in OBSOLETE_CMND_PATTERNS):
            findings.append({
                "severity": "MEDIUM",
                "article": "Nghị định 356/2025/NĐ-CP (Phân loại dữ liệu cơ bản)",
                "check": "data_categories.obsolete_cmnd",
                "message": f"Phát hiện CMND 9 số lỗi thời trong dữ liệu cơ bản: '{field}'.",
                "remediation": "Loại bỏ CMND 9 số cũ khỏi danh mục mặc định, sử dụng số định danh cá nhân / CCCD.",
            })
        if any(pat in norm_field for pat in MISCLASSIFIED_SENSITIVE_PATTERNS):
            findings.append({
                "severity": "HIGH",
                "article": "Nghị định 356/2025/NĐ-CP (Phân loại dữ liệu nhạy cảm)",
                "check": "data_categories.misclassified_sensitive",
                "message": f"Dữ liệu '{field}' thuộc nhóm Dữ liệu cá nhân nhạy cảm nhưng đang đặt ở nhóm cơ bản.",
                "remediation": "Chuyển trường dữ liệu này sang 'data_categories.sensitive' và áp dụng thông báo dữ liệu nhạy cảm.",
            })

    # 3. Article 41 Exemption Evaluation
    exemption = evaluate_article_41_exemption(app, org)
    if exemption["eligible"]:
        passed.append("Đủ điều kiện miễn trừ 5 năm theo Điều 41 NĐ 356/2025/NĐ-CP")
    else:
        passed.append("Đã đánh giá Điều 41 NĐ 356/2025/NĐ-CP: Cần lập DPIA và chỉ định DPO")

    # 4. Organization & DPO Contact
    if org.get("dpo_email") and org.get("dpo_name"):
        passed.append("Đã cấu hình thông tin liên hệ DPO")
    elif not exemption["eligible"]:
        findings.append({
            "severity": "HIGH",
            "article": "Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP",
            "check": "organization.dpo",
            "message": "Thiếu tên hoặc email của Bộ phận/Nhân sự bảo vệ dữ liệu cá nhân (DPO).",
            "remediation": "Chỉ định nhân sự/bộ phận DPO và công khai dpo_name, dpo_email.",
        })

    # 5. Consent Rules (Luat 91/2025/QH15)
    if consent.get("pre_ticked") is True:
        findings.append({
            "severity": "CRITICAL",
            "article": "Luật 91/2025/QH15 (Nguyên tắc đồng ý)",
            "check": "consent.pre_ticked",
            "message": "Ô checkbox tích chọn sẵn (pre-ticked) không hợp lệ theo Luật 91/2025/QH15.",
            "remediation": "Đặt pre_ticked = false và yêu cầu hành động xác nhận chủ động của chủ thể dữ liệu.",
        })
    else:
        passed.append("Không sử dụng ô checkbox tích chọn sẵn")

    if consent.get("explicit_checkbox") and consent.get("granular_purposes"):
        passed.append("Đã bật cơ chế đồng ý rõ ràng và tách biệt theo từng mục đích")
    else:
        findings.append({
            "severity": "HIGH",
            "article": "Luật 91/2025/QH15 (Sự đồng ý tách biệt)",
            "check": "consent.explicit_granular",
            "message": "Sự đồng ý phải rõ ràng và tách biệt theo từng mục đích xử lý.",
            "remediation": "Bật explicit_checkbox và granular_purposes.",
        })

    if consent.get("withdrawal_url"):
        passed.append("Đã cung cấp đường dẫn rút lại sự đồng ý")
    else:
        findings.append({
            "severity": "MEDIUM",
            "article": "Luật 91/2025/QH15 (Quyền rút lại sự đồng ý)",
            "check": "consent.withdrawal_url",
            "message": "Chưa cấu hình withdrawal_url để chủ thể dữ liệu rút lại sự đồng ý.",
            "remediation": "Cung cấp đường dẫn withdrawal_url rõ ràng, dễ tiếp cận.",
        })

    if consent.get("cookie_banner_present") and consent.get("blocks_non_essential_before_consent"):
        passed.append("Banner cookie chặn trình theo dõi không thiết yếu trước khi có sự đồng ý")
    else:
        findings.append({
            "severity": "HIGH",
            "article": "Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP (Theo dõi hành vi)",
            "check": "consent.cookie_banner",
            "message": "Thiếu banner cookie hoặc chưa chặn script theo dõi hành vi trước khi đồng ý.",
            "remediation": "Hiển thị banner cookie và chặn các thẻ phân tích/quảng cáo cho tới khi được đồng ý.",
        })

    # 6. Dual SLA Check: response <= 2 working days & full deletion <= 20 days
    resp_sla = processing.get("response_sla_working_days")
    del_sla = processing.get("deletion_completion_sla_days")

    if isinstance(resp_sla, (int, float)) and resp_sla <= 2:
        passed.append(f"Đạt SLA phản hồi ban đầu ({resp_sla} ngày làm việc <= 2 ngày làm việc)")
    else:
        findings.append({
            "severity": "HIGH",
            "article": "Nghị định 356/2025/NĐ-CP (SLA phản hồi ban đầu)",
            "check": "processing.response_sla_working_days",
            "message": f"SLA phản hồi ban đầu ({resp_sla}) vượt quá 02 ngày làm việc hoặc chưa thiết lập.",
            "remediation": "Thiết lập response_sla_working_days <= 2 theo quy định NĐ 356/2025/NĐ-CP.",
        })

    if isinstance(del_sla, (int, float)) and del_sla <= 20:
        passed.append(f"Đạt SLA hoàn tất xóa toàn bộ dữ liệu ({del_sla} ngày <= 20 ngày)")
    else:
        findings.append({
            "severity": "HIGH",
            "article": "Nghị định 356/2025/NĐ-CP (SLA hoàn tất xóa dữ liệu)",
            "check": "processing.deletion_completion_sla_days",
            "message": f"SLA hoàn tất xóa dữ liệu ({del_sla}) vượt quá 20 ngày hoặc chưa thiết lập.",
            "remediation": "Thiết lập deletion_completion_sla_days <= 20 (bao gồm bên xử lý/bên thứ ba) và nghiêm cấm khôi phục dữ liệu đã xóa.",
        })

    # 7. Cross-border transfer (60-day A05 filing)
    if cross_border.get("enabled"):
        if cross_border.get("a05_filing_prepared") and cross_border.get("safeguards"):
            passed.append("Đã chuẩn bị biện pháp bảo vệ và hồ sơ chuyển dữ liệu ra nước ngoài nộp Cục A05")
        else:
            findings.append({
                "severity": "CRITICAL",
                "article": "Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP (Chuyển dữ liệu ra nước ngoài)",
                "check": "cross_border_transfer.a05_filing",
                "message": "Có chuyển dữ liệu ra nước ngoài nhưng chưa chuẩn bị hồ sơ A05 hoặc biện pháp bảo vệ ràng buộc.",
                "remediation": "Lập và nộp 01 bản gốc Hồ sơ đánh giá tác động chuyển dữ liệu ra nước ngoài cho Cục A05 trong vòng 60 ngày.",
            })

    # 8. Sensitive / Children Data
    if app.get("processes_sensitive_data"):
        passed.append("Đã đánh dấu xử lý dữ liệu nhạy cảm để thông báo riêng và lập DPIA")
    if app.get("processes_children_data"):
        findings.append({
            "severity": "INFO",
            "article": "Luật 91/2025/QH15 (Dữ liệu cá nhân của trẻ em)",
            "check": "application.children_data",
            "message": "Xử lý dữ liệu trẻ em yêu cầu xác minh độ tuổi và sự đồng ý của cha, mẹ hoặc người giám hộ (trẻ từ đủ 7 tuổi trở lên).",
            "remediation": "Triển khai quy trình xác minh sự đồng ý của người đại diện hợp pháp.",
        })

    score = compute_score(findings)
    return {
        "tool": "vn-pdpd-privacy-audit",
        "version": "2.0.0",
        "legal_framework": "Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Nghị định 356/2025/NĐ-CP",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "source": source,
        "source_type": "json_config",
        "organization": org.get("name", "Unknown"),
        "compliance_score": score,
        "status": "PASS" if not any(f["severity"] in ("CRITICAL", "HIGH") for f in findings) else "ACTION_REQUIRED",
        "passed_count": len(passed),
        "finding_count": len(findings),
        "article_41_exemption": exemption,
        "dpia_required": not exemption["eligible"],
        "cross_border_required": bool(cross_border.get("enabled")),
        "passed": passed,
        "findings": findings,
    }


def has_active_nd13_citation(content: str) -> bool:
    """Detect if HTML still cites Decree 13/2023/ND-CP as active law."""
    norm = normalize_text(re.sub(r"<[^>]+>", " ", content))
    for match in re.finditer(r"13/2023(?:/nd-cp)?", norm):
        start = max(0, match.start() - 35)
        prefix = norm[start:match.start()]
        if "thay the" in prefix or "het hieu luc" in prefix:
            continue
        return True
    return False


def audit_html_content(content: str, source: str) -> dict[str, Any]:
    """Audit an HTML file (privacy policy or web page) for Law 91/2025 & ND 356/2025 compliance."""
    norm = normalize_text(re.sub(r"<[^>]+>", " ", content))
    findings: list[dict[str, str]] = []
    passed: list[str] = []

    # Check OUTDATED_LAW (Decree 13/2023/ND-CP cited as active law)
    if has_active_nd13_citation(content):
        findings.append({
            "severity": "HIGH",
            "code": "OUTDATED_LAW",
            "article": "Nghị định 356/2025/NĐ-CP (Hiệu lực từ 01/01/2026)",
            "check": "html.outdated_law",
            "message": "OUTDATED_LAW: Tài liệu HTML vẫn viện dẫn Nghị định 13/2023/NĐ-CP đã hết hiệu lực.",
            "remediation": "Cập nhật căn cứ pháp lý sang Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định số 356/2025/NĐ-CP.",
        })
    else:
        passed.append("Không viện dẫn Nghị định 13/2023/NĐ-CP hết hiệu lực")

    for key, label, keywords in MANDATORY_DISCLOSURES:
        if any(kw in norm for kw in keywords):
            passed.append(f"Đã có nội dung công khai: {label}")
        else:
            findings.append({
                "severity": "HIGH",
                "article": "Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP",
                "check": f"html_disclosure.{key}",
                "message": f"Chưa tìm thấy nội dung công khai rõ ràng cho: {label}",
                "remediation": f"Bổ sung mục trình bày đầy đủ về {label}.",
            })

    # Pre-ticked checkbox check
    if re.search(r"<input[^>]*type=[\"']checkbox[\"'][^>]*\bchecked\b", content, re.IGNORECASE):
        findings.append({
            "severity": "CRITICAL",
            "article": "Luật 91/2025/QH15 (Nguyên tắc đồng ý)",
            "check": "html.pre_ticked_checkbox",
            "message": "Phát hiện ô checkbox tích chọn sẵn trong HTML.",
            "remediation": "Xóa thuộc tính 'checked' khỏi các ô checkbox đồng ý.",
        })
    else:
        passed.append("Không có ô checkbox tích chọn sẵn trong HTML")

    # Cookie banner & reject parity
    has_banner = bool(re.search(r"(cookie[-_]?banner|cookie[-_]?consent|thong bao.*cookie)", norm, re.IGNORECASE))
    has_reject = bool(re.search(r"(reject|tu choi|decline)", norm, re.IGNORECASE))
    if has_banner and has_reject:
        passed.append("Có banner cookie kèm nút từ chối ngang hàng")
    elif has_banner:
        findings.append({
            "severity": "MEDIUM",
            "article": "Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP",
            "check": "html.cookie_reject_parity",
            "message": "Có banner cookie nhưng thiếu nút từ chối cookie không thiết yếu.",
            "remediation": "Thêm nút 'Từ chối cookie không thiết yếu' ngang hàng với nút Đồng ý.",
        })
    else:
        findings.append({
            "severity": "MEDIUM",
            "article": "Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP",
            "check": "html.cookie_banner",
            "message": "Không phát hiện banner thông báo cookie trong HTML.",
            "remediation": "Bổ sung banner cookie có nút đồng ý, từ chối và liên kết rút lại sự đồng ý.",
        })

    # Behavioral trackers flagged as Sensitive Personal Data under ND 356/2025/ND-CP
    for name, pattern in TRACKER_PATTERNS:
        if re.search(pattern, content, re.IGNORECASE):
            findings.append({
                "severity": "MEDIUM",
                "article": "Nghị định 356/2025/NĐ-CP (Dữ liệu cá nhân nhạy cảm - Theo dõi hành vi)",
                "check": f"html.sensitive_tracker.{name.lower().replace(' ', '_').replace('/', '_')}",
                "message": f"Phát hiện trình theo dõi hành vi ({name}) - thuộc nhóm Dữ liệu cá nhân nhạy cảm theo NĐ 356/2025/NĐ-CP.",
                "remediation": f"Chặn {name} trước khi có sự đồng ý rõ ràng và thông báo đây là dữ liệu cá nhân nhạy cảm.",
            })

    score = compute_score(findings)
    return {
        "tool": "vn-pdpd-privacy-audit",
        "version": "2.0.0",
        "legal_framework": "Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 & Nghị định 356/2025/NĐ-CP",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "source": source,
        "source_type": "html",
        "compliance_score": score,
        "status": "PASS" if not any(f["severity"] in ("CRITICAL", "HIGH") for f in findings) else "ACTION_REQUIRED",
        "passed_count": len(passed),
        "finding_count": len(findings),
        "passed": passed,
        "findings": findings,
    }


def compute_score(findings: list[dict[str, str]]) -> int:
    """Compute a 0-100 compliance score based on finding severities."""
    penalties = {"CRITICAL": 25, "HIGH": 10, "MEDIUM": 5, "INFO": 0}
    total_penalty = sum(penalties.get(f.get("severity", "INFO"), 0) for f in findings)
    return max(0, 100 - total_penalty)


def format_markdown(report: dict[str, Any]) -> str:
    """Render audit report as concise Vietnamese Markdown."""
    lines = [
        "# Báo cáo Kiểm toán Tuân thủ Bảo vệ Dữ liệu Cá nhân Việt Nam",
        "",
        f"- **Căn cứ pháp lý**: {report.get('legal_framework')}",
        f"- **Nguồn kiểm toán**: `{report.get('source')}` ({report.get('source_type')})",
        f"- **Trạng thái**: **{report.get('status')}**",
        f"- **Điểm tuân thủ**: **{report.get('compliance_score')}/100**",
        f"- **Số mục đạt**: {report.get('passed_count')}",
        f"- **Số phát hiện**: {report.get('finding_count')}",
        f"- **Thời gian (UTC)**: {report.get('timestamp_utc')}",
    ]
    exemption = report.get("article_41_exemption")
    if isinstance(exemption, dict):
        lines.append(f"- **Miễn trừ Điều 41 NĐ 356/2025**: {'Có' if exemption.get('eligible') else 'Không'} - {exemption.get('reason')}")

    lines.extend(["", "## Các phát hiện cần khắc phục", ""])
    findings = report.get("findings", [])
    if not findings:
        lines.append("Không phát hiện khoảng trống tuân thủ nào.")
    else:
        for idx, item in enumerate(findings, start=1):
            code_prefix = f"[{item['code']}] " if item.get("code") else ""
            lines.append(f"{idx}. **[{item['severity']}]** {code_prefix}`{item['check']}` ({item['article']})")
            lines.append(f"   - Vấn đề: {item['message']}")
            lines.append(f"   - Khuyến nghị: {item['remediation']}")
    lines.append("")
    lines.append("## Các mục đạt yêu cầu")
    lines.append("")
    for p in report.get("passed", []):
        lines.append(f"- [x] {p}")
    return "\n".join(lines) + "\n"


def generate_consent_template(org_name: str, website: str, dpo_email: str) -> str:
    """Generate a Decree 30/2020/ND-CP aligned Vietnamese Data Processing Consent Form."""
    return f"""CÔNG TY: {org_name.upper()}
CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM
Độc lập - Tự do - Hạnh phúc
----------------------------------------

VĂN BẢN ĐỒNG Ý XỬ LÝ DỮ LIỆU CÁ NHÂN
(Theo Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định số 356/2025/NĐ-CP)

Tôi xác nhận đã đọc, hiểu rõ và đồng ý cho {org_name} ({website}) thu thập và xử lý dữ liệu cá nhân của tôi theo các mục đích cụ thể sau:
[ ] 1. Cung cấp dịch vụ tài khoản và thực hiện hợp đồng (Bắt buộc).
[ ] 2. Phân tích hành vi và tối ưu trải nghiệm người dùng (Dữ liệu nhạy cảm theo NĐ 356/2025/NĐ-CP - Tùy chọn).
[ ] 3. Gửi thông tin khuyến mãi, tiếp thị (Tùy chọn).

Tôi được thông báo về quyền truy cập, chỉnh sửa, xóa, hạn chế xử lý và rút lại sự đồng ý bất kỳ lúc nào qua email: {dpo_email}.
Yêu cầu xóa/hạn chế xử lý được phản hồi ban đầu trong vòng 02 ngày làm việc và hoàn tất xóa toàn bộ dữ liệu trong vòng 20 ngày (nghiêm cấm khôi phục dữ liệu đã xóa).
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Kiểm toán cấu hình JSON, chính sách HTML hoặc thư mục theo Luật 91/2025/QH15 & NĐ 356/2025/NĐ-CP."
    )
    parser.add_argument("target", nargs="?", help="Đường dẫn tới file JSON, file HTML hoặc thư mục cần kiểm toán")
    parser.add_argument("--format", choices=["json", "md"], default="json", help="Định dạng đầu ra (mặc định: json)")
    parser.add_argument("--output", help="Đường dẫn file xuất báo cáo (tùy chọn)")
    parser.add_argument("--generate-consent", action="store_true", help="Tạo mẫu Văn bản đồng ý tiếng Việt chuẩn NĐ 30/2020/NĐ-CP")
    parser.add_argument("--org", default="Công ty TNHH Example Vietnam", help="Tên tổ chức khi tạo mẫu")
    parser.add_argument("--website", default="https://example.vn", help="Website khi tạo mẫu")
    parser.add_argument("--dpo-email", default="dpo@example.vn", help="Email DPO khi tạo mẫu")

    args = parser.parse_args()

    if args.generate_consent:
        text = generate_consent_template(args.org, args.website, args.dpo_email)
        if args.output:
            Path(args.output).write_text(text, encoding="utf-8")
        else:
            print(text)
        return 0

    if not args.target:
        parser.print_help()
        return 1

    target_path = Path(args.target)
    if not target_path.exists():
        print(f"Error: Target not found: {target_path}", file=sys.stderr)
        return 2

    if target_path.is_file() and target_path.suffix.lower() == ".json":
        data = json.loads(target_path.read_text(encoding="utf-8"))
        report = audit_json_config(data, str(target_path))
    elif target_path.is_file():
        content = target_path.read_text(encoding="utf-8", errors="replace")
        report = audit_html_content(content, str(target_path))
    else:
        html_files = list(target_path.rglob("*.html")) + list(target_path.rglob("*.htm"))
        if not html_files:
            print(f"Error: No HTML files found in directory: {target_path}", file=sys.stderr)
            return 2
        combined = "\n".join(f.read_text(encoding="utf-8", errors="replace") for f in html_files)
        report = audit_html_content(combined, str(target_path))

    rendered = json.dumps(report, indent=2, ensure_ascii=False) if args.format == "json" else format_markdown(report)
    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    else:
        print(rendered)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
