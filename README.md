# vn-pdpd-privacy-audit

Zero-dependency compliance auditing and legal template toolkit for **Vietnam Personal Data Protection** (**Decree 13/2023/ND-CP** & **Law on Personal Data Protection 2025/2026**).

Bo cong cu kiem toan tuan thu va tao bieu mau phap ly khong phu thuoc thu vien ngoai cho **Bao ve du lieu ca nhan Viet Nam** (**Nghi dinh 13/2023/ND-CP** & **Luat Bao ve du lieu ca nhan 2025/2026**).

---

## Capabilities / Tinh nang chinh

- **11 Mandatory Disclosures Audit (Article 13)**: Checks JSON configs and HTML privacy policies for all 11 required disclosures (purpose, data types, processing methods, third parties, risks, retention, subject rights, deletion/restriction 72h SLA, controller identity, DPO contact, cross-border notice).
- **Consent & Cookie Scanner (Article 11)**: Scans HTML/JS files for pre-ticked checkboxes, cookie consent banners, reject-button parity, withdrawal links, and third-party trackers.
- **DPIA & Cross-Border Transfer Generator (Articles 24 & 25)**: Produces structured DPIA and Cross-Border Transfer Impact Assessment checklists for 60-day A05 filing.
- **Decree 30/2020/ND-CP Legal Templates**: Ready-to-print A4 Vietnamese Privacy Policy (`templates/privacy-policy-nd30.html`) and Consent Form generator.

## Inputs & Outputs / Dau vao & Dau ra

- **Inputs**: Application privacy config JSON (`templates/sample-app-config.json`), HTML privacy policies or web pages (`templates/privacy-policy-nd30.html`), or source directories.
- **Outputs**: Compliance audit reports (`json` or `md`), DPIA checklists (`md` or `json`), consent scan summaries, and Vietnamese legal templates.

## Installation / Cai dat

No package installation required (`pip` or `npm` dependencies = 0). Requires Python 3.12+ and/or Node.js 26+.

```bash
git clone https://github.com/vbc-official/vn-pdpd-privacy-audit.git
cd vn-pdpd-privacy-audit
```

## Primary CLI Commands / Cac lenh CLI chinh

```bash
# Audit JSON config or HTML privacy policy (Python 3.12 stdlib)
python scripts/pdpd_audit.py templates/sample-app-config.json --format md
python scripts/pdpd_audit.py templates/privacy-policy-nd30.html --format json

# Generate DPIA & Cross-Border Transfer checklist (Node 26 native TypeScript)
node scripts/dpia_generator.ts --input templates/sample-app-config.json --format md

# Scan HTML/JS for cookie banners & trackers (Node 26)
node scripts/consent_scanner.js templates/privacy-policy-nd30.html --json

# POSIX Bash / Windows PowerShell wrappers
./scripts/run_pdpd_audit.sh audit templates/sample-app-config.json --format json
.\scripts\Invoke-PdpdAudit.ps1 -Mode Audit -Target .\templates\sample-app-config.json -Format md
```

## License

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
