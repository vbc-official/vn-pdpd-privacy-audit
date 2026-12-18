#!/usr/bin/env python3
"""Vietnam Personal Data Protection (Decree 13/2023/ND-CP & PDP Law 2025/2026) CLI Auditor.

Audits JSON application configs, HTML privacy policies, or source directories for:
- 11 mandatory privacy disclosures (Article 13)
- Consent & cookie banner compliance (Article 11)
- DPIA readiness (Article 24)
- Cross-border data transfer impact assessment readiness (Article 25)
- Decree 30/2020/ND-CP Vietnamese legal template generation
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

MANDATORY_DISCLOSURES: list[tuple[str, str, list[str]]] = [
    ("purpose", "Muc dich xu ly (Purpose of processing)", ["muc dich", "purpose"]),
    ("data_types", "Loai du lieu ca nhan (Data categories)", ["loai du lieu", "du lieu ca nhan co ban", "data_types", "data categories"]),
    ("processing_methods", "Cach thuc xu ly (Processing methods)", ["cach thuc xu ly", "processing method", "ma hoa", "tls"]),
    ("third_parties", "Ben thu ba co lien quan (Related third parties)", ["ben thu ba", "third part", "nha cung cap"]),
    ("risks_and_consequences", "Hau qua, thiet hai khong mong muon (Risks & consequences)", ["hau qua", "thiet hai", "rui ro", "risk", "consequence"]),
    ("retention_period", "Thoi gian bat dau va ket thuc xu ly (Retention period)", ["thoi gian", "luu tru", "retention", "thang"]),
    ("subject_rights", "Quyen cua chu the du lieu (Data subject rights)", ["quyen cua chu the", "subject right", "rut lai su dong y"]),
    ("deletion_restriction_process", "Cach thuc xoa, huy, han che xu ly (Deletion & restriction)", ["xoa", "huy", "han che xu ly", "deletion", "72 gio"]),
    ("controller_identity", "Thong tin ben kiem soat / xu ly (Controller identity)", ["ben kiem soat", "ma so doanh nghiep", "controller", "tax_id"]),
    ("dpo_contact", "Thong tin DPO / Bo phan bao ve du lieu (DPO contact)", ["dpo", "bo phan bao ve du lieu", "phu trach"]),
    ("cross_border_notice", "Chuyen du lieu ra nuoc ngoai (Cross-border transfer)", ["nuoc ngoai", "cross-border", "cross border", "singapore", "hoa ky"]),
]

TRACKER_PATTERNS: list[tuple[str, str]] = [
    ("Google Tag Manager / Analytics", r"(googletagmanager\.com|gtag\(|google-analytics\.com)"),
    ("Meta / Facebook Pixel", r"(connect\.facebook\.net|fbq\()"),
    ("TikTok Pixel", r"(analytics\.tiktok\.com|ttq\.)"),
    ("Hotjar", r"(static\.hotjar\.com|hj\()"),
    ("Mixpanel", r"(cdn\.mxpnl\.com|mixpanel\.)"),
    ("Segment", r"(cdn\.segment\.com|analytics\.load\()"),
]


def normalize_text(text: str) -> str:
    """Lowercase and collapse whitespace for resilient keyword matching."""
    return re.sub(r"\s+", " ", text.lower()).strip()


def audit_json_config(data: dict[str, Any], source: str) -> dict[str, Any]:
    """Audit a structured application privacy config JSON against Decree 13/2023/ND-CP."""
    findings: list[dict[str, str]] = []
    passed: list[str] = []

    org = data.get("organization", {})
    app = data.get("application", {})
    processing = data.get("processing", {})
    consent = data.get("consent", {})
    cross_border = data.get("cross_border_transfer", {})
    disclosures = data.get("privacy_policy_disclosures", {})

    # 1. 11 Mandatory Disclosures
    missing_disclosures: list[str] = []
    for key, label, _ in MANDATORY_DISCLOSURES:
        if disclosures.get(key) is True:
            passed.append(f"Disclosure present: {label}")
        else:
            missing_disclosures.append(label)
            findings.append({
                "severity": "HIGH",
                "article": "Article 13 (Decree 13/2023/ND-CP)",
                "check": f"disclosure.{key}",
                "message": f"Missing mandatory privacy disclosure: {label}",
                "remediation": f"Add '{key}: true' and document {label} in your privacy policy.",
            })

    # 2. Organization & DPO Contact
    if org.get("dpo_email") and org.get("dpo_name"):
        passed.append("DPO contact configured")
    else:
        findings.append({
            "severity": "HIGH",
            "article": "Article 13 & Article 24",
            "check": "organization.dpo",
            "message": "DPO name or email is missing.",
            "remediation": "Appoint a DPO/privacy contact and publish dpo_name and dpo_email.",
        })

    # 3. Consent Rules (Article 11)
    if consent.get("pre_ticked") is True:
        findings.append({
            "severity": "CRITICAL",
            "article": "Article 11.2 (Decree 13/2023/ND-CP)",
            "check": "consent.pre_ticked",
            "message": "Pre-ticked consent checkboxes are invalid under Vietnam PDPD.",
            "remediation": "Set pre_ticked to false and require an affirmative user action.",
        })
    else:
        passed.append("No pre-ticked consent checkboxes")

    if consent.get("explicit_checkbox") and consent.get("granular_purposes"):
        passed.append("Explicit and granular consent enabled")
    else:
        findings.append({
            "severity": "HIGH",
            "article": "Article 11 (Decree 13/2023/ND-CP)",
            "check": "consent.explicit_granular",
            "message": "Consent must be explicit and separated by processing purpose.",
            "remediation": "Enable explicit_checkbox and granular_purposes.",
        })

    if consent.get("withdrawal_url"):
        passed.append("Consent withdrawal mechanism provided")
    else:
        findings.append({
            "severity": "MEDIUM",
            "article": "Article 12 (Decree 13/2023/ND-CP)",
            "check": "consent.withdrawal_url",
            "message": "No consent withdrawal URL or mechanism specified.",
            "remediation": "Provide a clear withdrawal_url for data subjects.",
        })

    if consent.get("cookie_banner_present") and consent.get("blocks_non_essential_before_consent"):
        passed.append("Cookie banner blocks non-essential tracking before consent")
    else:
        findings.append({
            "severity": "HIGH",
            "article": "Article 11 & Cookie Compliance",
            "check": "consent.cookie_banner",
            "message": "Cookie banner missing or non-essential scripts fire prior to consent.",
            "remediation": "Display a cookie consent banner and block analytics/marketing tags until consent.",
        })

    # 4. Deletion SLA (72 hours)
    sla = processing.get("deletion_sla_hours")
    if isinstance(sla, (int, float)) and sla <= 72:
        passed.append(f"Deletion SLA compliant ({sla}h <= 72h)")
    else:
        findings.append({
            "severity": "HIGH",
            "article": "Article 16 & 17 (Decree 13/2023/ND-CP)",
            "check": "processing.deletion_sla_hours",
            "message": f"Deletion/restriction SLA ({sla}) exceeds 72 hours or is unset.",
            "remediation": "Set deletion_sla_hours <= 72 and implement operational fulfillment.",
        })

    # 5. Cross-border transfer (Article 25)
    if cross_border.get("enabled"):
        if cross_border.get("a05_filing_prepared") and cross_border.get("safeguards"):
            passed.append("Cross-border transfer safeguards and A05 dossier prepared")
        else:
            findings.append({
                "severity": "CRITICAL",
                "article": "Article 25 (Decree 13/2023/ND-CP)",
                "check": "cross_border_transfer.a05_filing",
                "message": "Cross-border transfer enabled without A05 dossier or binding safeguards.",
                "remediation": "Prepare Cross-Border Transfer Impact Assessment for A05 within 60 days.",
            })

    # 6. Sensitive / Children Data
    if app.get("processes_sensitive_data"):
        passed.append("Sensitive data processing flagged for explicit notice and DPIA")
    if app.get("processes_children_data"):
        findings.append({
            "severity": "INFO",
            "article": "Article 20 (Decree 13/2023/ND-CP)",
            "check": "application.children_data",
            "message": "Children's data processing requires age verification and parental consent (age >= 7).",
            "remediation": "Ensure verifiable guardian consent workflow is implemented.",
        })

    score = compute_score(findings)
    return {
        "tool": "vn-pdpd-privacy-audit",
        "version": "1.0.0",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "source": source,
        "source_type": "json_config",
        "organization": org.get("name", "Unknown"),
        "compliance_score": score,
        "status": "PASS" if not any(f["severity"] in ("CRITICAL", "HIGH") for f in findings) else "ACTION_REQUIRED",
        "passed_count": len(passed),
        "finding_count": len(findings),
        "passed": passed,
        "findings": findings,
        "dpia_required": True,
        "cross_border_required": bool(cross_border.get("enabled")),
    }


def audit_html_content(content: str, source: str) -> dict[str, Any]:
    """Audit an HTML file (privacy policy or web page) for PDPD disclosures and consent controls."""
    norm = normalize_text(re.sub(r"<[^>]+>", " ", content))
    findings: list[dict[str, str]] = []
    passed: list[str] = []

    for key, label, keywords in MANDATORY_DISCLOSURES:
        if any(kw in norm for kw in keywords):
            passed.append(f"Disclosure keyword matched: {label}")
        else:
            findings.append({
                "severity": "HIGH",
                "article": "Article 13 (Decree 13/2023/ND-CP)",
                "check": f"html_disclosure.{key}",
                "message": f"No clear disclosure found for: {label}",
                "remediation": f"Add a section covering {label}.",
            })

    # Pre-ticked checkbox check
    if re.search(r"<input[^>]*type=[\"']checkbox[\"'][^>]*\bchecked\b", content, re.IGNORECASE):
        findings.append({
            "severity": "CRITICAL",
            "article": "Article 11.2 (Decree 13/2023/ND-CP)",
            "check": "html.pre_ticked_checkbox",
            "message": "Detected pre-checked checkbox in HTML.",
            "remediation": "Remove the 'checked' attribute from consent checkboxes.",
        })
    else:
        passed.append("No pre-checked consent checkboxes detected in HTML")

    # Cookie banner & reject parity
    has_banner = bool(re.search(r"(cookie[-_]?banner|cookie[-_]?consent|thong bao.*cookie)", content, re.IGNORECASE))
    has_reject = bool(re.search(r"(reject|tu choi|decline)", content, re.IGNORECASE))
    if has_banner and has_reject:
        passed.append("Cookie banner with reject/decline option detected")
    elif has_banner:
        findings.append({
            "severity": "MEDIUM",
            "article": "Article 11 (Decree 13/2023/ND-CP)",
            "check": "html.cookie_reject_parity",
            "message": "Cookie banner found without an explicit reject/decline control.",
            "remediation": "Add a 'Tu choi' / 'Reject non-essential' button alongside Accept.",
        })
    else:
        findings.append({
            "severity": "MEDIUM",
            "article": "Article 11 & Cookie Compliance",
            "check": "html.cookie_banner",
            "message": "No cookie consent banner markup detected.",
            "remediation": "Include a cookie consent banner with accept/reject/withdraw controls.",
        })

    # Unguarded trackers
    for name, pattern in TRACKER_PATTERNS:
        if re.search(pattern, content, re.IGNORECASE):
            findings.append({
                "severity": "MEDIUM",
                "article": "Article 11 & Article 13",
                "check": f"html.tracker.{name.lower().replace(' ', '_')}",
                "message": f"Third-party tracker detected ({name}). Ensure it is blocked prior to consent and disclosed.",
                "remediation": f"Gate {name} initialization behind user consent and list it under third parties.",
            })

    score = compute_score(findings)
    return {
        "tool": "vn-pdpd-privacy-audit",
        "version": "1.0.0",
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
    """Render audit report as concise Markdown."""
    lines = [
        f"# Vietnam PDPD Compliance Audit Report",
        "",
        f"- **Source**: `{report.get('source')}` ({report.get('source_type')})",
        f"- **Status**: **{report.get('status')}**",
        f"- **Compliance Score**: **{report.get('compliance_score')}/100**",
        f"- **Passed Checks**: {report.get('passed_count')}",
        f"- **Findings**: {report.get('finding_count')}",
        f"- **Timestamp (UTC)**: {report.get('timestamp_utc')}",
        "",
        "## Findings",
        "",
    ]
    findings = report.get("findings", [])
    if not findings:
        lines.append("No compliance gaps detected.")
    else:
        for idx, item in enumerate(findings, start=1):
            lines.append(f"{idx}. **[{item['severity']}]** `{item['check']}` ({item['article']})")
            lines.append(f"   - Issue: {item['message']}")
            lines.append(f"   - Remediation: {item['remediation']}")
    lines.append("")
    lines.append("## Passed Checks")
    lines.append("")
    for p in report.get("passed", []):
        lines.append(f"- [x] {p}")
    return "\n".join(lines) + "\n"


def generate_consent_template(org_name: str, website: str, dpo_email: str) -> str:
    """Generate a Decree 30/2020/ND-CP aligned Vietnamese Data Processing Consent Form."""
    return f"""CONG TY: {org_name.upper()}
CONG HOA XA HOI CHU NGHIA VIET NAM
Doc lap - Tu do - Hanh phuc
----------------------------------------

VAN BAN DONG Y XU LY DU LIEU CA NHAN
(Theo Nghi dinh 13/2023/ND-CP va Luat Bao ve du lieu ca nhan)

Toi xac nhan da doc, hieu ro va dong y cho {org_name} ({website}) thu thap va xu ly du lieu ca nhan cua toi theo cac muc dich cu the sau:
[ ] 1. Cung cap dich vu tai khoan va thuc hien hop dong (Bat buoc).
[ ] 2. Phan tich hieu nang he thong va cai thien trai nghiem nguoi dung (Tuy chon).
[ ] 3. Gui thong tin khuyen mai, tiep thi (Tuy chon).

Toi duoc thong bao ve quyen truy cap, chinh sua, xoa, han che xu ly va rut lai su dong y bat ky luc nao qua email: {dpo_email}.
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit configs, HTML policies, or directories for Vietnam PDPD compliance (Decree 13/2023/ND-CP)."
    )
    parser.add_argument("target", nargs="?", help="Path to JSON config, HTML file, or directory to audit")
    parser.add_argument("--format", choices=["json", "md"], default="json", help="Output format (default: json)")
    parser.add_argument("--output", help="Optional output file path")
    parser.add_argument("--generate-consent", action="store_true", help="Generate a Vietnamese consent form template")
    parser.add_argument("--org", default="Cong ty TNHH Example Vietnam", help="Organization name for template generation")
    parser.add_argument("--website", default="https://example.vn", help="Website for template generation")
    parser.add_argument("--dpo-email", default="dpo@example.vn", help="DPO email for template generation")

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
