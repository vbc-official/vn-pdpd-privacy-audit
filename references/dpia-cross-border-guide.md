# DPIA & Cross-Border Data Transfer Guide (Decree 13/2023/ND-CP)

This guide outlines the mandatory structure and filing requirements for:
1. **DPIA** - Ho so Danh gia tac dong xu ly du lieu ca nhan (Article 24, Decree 13/2023/ND-CP)
2. **Cross-Border Transfer Impact Assessment** - Ho so Danh gia tac dong chuyen du lieu ca nhan ra nuoc ngoai (Article 25, Decree 13/2023/ND-CP)

## 1. When Is a DPIA Required?

Every Data Controller, Data Controller-and-Processor, and Data Processor must prepare and maintain a DPIA from the start of personal data processing and submit 01 original copy to the **Department of Cybersecurity and High-Tech Crime Prevention (A05 - Ministry of Public Security)** within **60 days** of commencing processing.

## 2. Mandatory DPIA Contents (Article 24)

1. **Organization Details**: Legal name, address, tax/enterprise code, phone, email, website, and DPO contact.
2. **Processing Purposes & Legal Basis**: Specific purposes and consent/statutory basis.
3. **Data Categories & Volume**: Basic vs. sensitive data, estimated number of data subjects, and whether children's data is processed.
4. **Processing Methods & Third Parties**: Data flow, processors, sub-processors, and retention duration.
5. **Risk Assessment & Safeguards**:
   - Technical controls: TLS in transit, AES-256 at rest, RBAC, MFA, audit logging, pseudonymization.
   - Organizational controls: DPO appointment, staff NDA/training, incident response plan (72-hour breach notification).
6. **Data Subject Rights Workflow**: How users exercise access, correction, deletion, restriction, and consent withdrawal within 72 hours.
7. **Retention & Destruction**: Automated purge schedules and secure erasure procedures.

## 3. When Is a Cross-Border Transfer Impact Assessment Required?

Under Article 25, a Cross-Border Transfer Impact Assessment is required whenever personal data of Vietnamese citizens is:
- Stored on servers located outside Vietnam (e.g., AWS Singapore/US, GCP, Azure, SaaS CRMs);
- Transferred to an overseas parent company, affiliate, vendor, or analytics provider;
- Accessed remotely from outside Vietnam by overseas staff or support engineers.

Submission deadline: **60 days** from the date of transfer to **A05 (Ministry of Public Security)**, with updates required within **10 days** of material changes (Article 26).

## 4. Mandatory Cross-Border Transfer Contents (Article 25)

1. **Transferor & Recipient Details**: Full legal names, jurisdictions, addresses, and contact points of both Vietnamese sender and foreign recipient(s).
2. **Purpose & Categories**: Specific data fields transferred and why cross-border transfer is necessary.
3. **Destination Countries & Cloud Regions**: Exact countries/regions where data is stored or processed.
4. **Binding Transfer Safeguards**: Data Processing Agreements (DPA), Standard Contractual Clauses (SCCs), encryption key management, and access controls.
5. **Written Consent Proof**: Confirmation that data subjects were notified of and consented to cross-border transfer.
6. **Annual / Ad-hoc Review**: Audit schedule and mechanism to suspend transfer if ordered by A05.

## 5. Decree 30/2020/ND-CP Formatting Rules for Vietnamese Filings

When printing or exporting formal Vietnamese compliance documents (Privacy Policy, DPIA, Consent Form):
- **Paper size**: A4 (210mm x 297mm)
- **Margins**: Top 20-25mm, Bottom 20-25mm, Left 30-35mm, Right 15-20mm
- **Typography**: Times New Roman, 13-14pt body text, 1.3-1.5 line spacing
- **Header**: Organization name (left) and `CONG HOA XA HOI CHU NGHIA VIET NAM / Doc lap - Tu do - Hanh phuc` (right)
- **Footer**: Signature block (`DAI DIEN TO CHUC` / `NGUOI LAP HO SO`) with date and place.
