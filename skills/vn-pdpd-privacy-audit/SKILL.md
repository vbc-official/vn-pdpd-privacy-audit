---
name: vn-pdpd-privacy-audit
description: Audit websites, apps, HTML policies, and JSON configs for Vietnam Personal Data Protection compliance (Decree 13/2023/ND-CP & PDP Law 2025/2026), scan cookie/consent banners, and generate Decree 30/2020/ND-CP DPIA and privacy templates.
---

# Vietnam PDPD Privacy Audit (`vn-pdpd-privacy-audit`)

Use this skill whenever the user needs to audit a website, app, HTML privacy policy, or configuration for **Vietnam Personal Data Protection (Decree 13/2023/ND-CP and the Law on Personal Data Protection 2025/2026)**, or generate **Decree 30/2020/ND-CP** compliant Vietnamese legal templates (Privacy Policy, DPIA, Cross-Border Transfer Impact Assessment, Consent Form).

## Capabilities

1. **11 Mandatory Privacy Disclosures Audit (Article 13, Decree 13/2023/ND-CP)**:
   - Purpose, data categories (basic vs. sensitive), processing methods, related third parties, risks & consequences, retention period, data subject rights, deletion/restriction workflow (72h SLA), controller identity, DPO contact, and cross-border transfer notice.
2. **Consent & Cookie Compliance Scanner (Article 11)**:
   - Detects pre-ticked checkboxes, missing cookie banners, lack of reject/decline parity, missing withdrawal links, and unguarded third-party trackers (GTM/GA, Meta Pixel, TikTok, Hotjar, Mixpanel, Segment).
3. **DPIA & Cross-Border Transfer Readiness (Articles 24 & 25)**:
   - Generates structured DPIA (Ho so Danh gia tac dong xu ly du lieu ca nhan) and Cross-Border Transfer Impact Assessment checklists for 60-day filing with A05 (Ministry of Public Security).
4. **Decree 30/2020/ND-CP Legal Templates**:
   - Printable A4 Vietnamese Privacy Policy (`templates/privacy-policy-nd30.html`) and Consent Form generation (`--generate-consent`).

## Workflow

1. **Audit App Config or HTML Policy**:
   ```bash
   python scripts/pdpd_audit.py templates/sample-app-config.json --format md
   python scripts/pdpd_audit.py templates/privacy-policy-nd30.html --format json
   ```
2. **Scan Consent & Trackers**:
   ```bash
   node scripts/consent_scanner.js templates/privacy-policy-nd30.html --json
   ```
3. **Generate DPIA & Cross-Border Checklist**:
   ```bash
   node scripts/dpia_generator.ts --input templates/sample-app-config.json --format md
   ```
4. **Review Statutory References**:
   - Read `references/pdpd-checklist-nd13-2023.md` for Article 11/13/16/17 requirements and 72-hour / 60-day SLAs.
   - Read `references/dpia-cross-border-guide.md` for Article 24/25 A05 dossier structure and Decree 30/2020 formatting rules.
