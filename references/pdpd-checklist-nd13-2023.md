# Vietnam PDPD Compliance Checklist (Decree 13/2023/ND-CP & PDP Law 2025/2026)

This reference summarizes the mandatory personal data protection requirements under **Decree 13/2023/ND-CP** (effective July 1, 2023) and the **Law on Personal Data Protection (Luat Bao ve du lieu ca nhan 2025/2026)** for websites, mobile apps, and enterprise systems operating in Vietnam.

## 1. Data Classification (Article 2, Decree 13/2023/ND-CP)

- **Basic Personal Data (Du lieu ca nhan co ban)**: Full name, date of birth, gender, nationality, residential address, phone number, email, ID/CCCD/passport number, license plate, marital status, digital account/history.
- **Sensitive Personal Data (Du lieu ca nhan nhay cam)**: Political/religious views, health/biometric data, genetic data, racial/ethnic origin, sexual orientation, criminal records, financial/banking/credit data, precise location data.

## 2. Consent Requirements (Article 11, Decree 13/2023/ND-CP)

1. **Explicit & Affirmative**: Silence or pre-ticked checkboxes do NOT constitute valid consent.
2. **Granular**: Separate consent is required for distinct purposes (e.g., core service vs. marketing/analytics/third-party sharing).
3. **Verifiable**: Must be expressed in a printable/reproducible format (written, voice, electronic tick, SMS, email).
4. **Withdrawable**: Data subjects must be able to withdraw consent easily without hidden friction.
5. **Sensitive Data Notice**: When processing sensitive personal data, the data subject must be explicitly informed that the data is sensitive.

## 3. The 11 Mandatory Privacy Notice Disclosures (Article 13, Decree 13/2023/ND-CP)

Before processing personal data, the Data Controller / Processor must notify the data subject of:

1. **Purpose of processing (Muc dich xu ly)**: Why each category of data is collected.
2. **Type of personal data (Loai du lieu ca nhan)**: Exact list of basic and sensitive data fields.
3. **Processing methods (Cach thuc xu ly)**: Collection, recording, analysis, storage, encryption, sharing, deletion.
4. **Related third parties (Ben thu ba co lien quan)**: Organizations/individuals receiving or co-processing data (cloud, payment, analytics, SDKs).
5. **Undesirable consequences & risks (Hau qua, thiet hai khong mong muon)**: Potential risks (breach, unauthorized access) and mitigation measures.
6. **Start and end time of processing (Thoi gian bat dau va ket thuc xu ly)**: Retention schedule and deletion triggers.
7. **Data subject rights (Quyen cua chu the du lieu)**: Right to know, consent, access, withdraw consent, delete, restrict processing, object, complain, and claim damages (Article 9).
8. **Deletion, destruction & restriction procedures (Cach thuc xoa, huy, han che xu ly)**: Practical mechanism and SLA (typically within 72 hours per Article 16/17).
9. **Data Controller & Processor identity (Thong tin ben kiem soat / xu ly du lieu)**: Legal entity name, tax ID/registration, address.
10. **DPO / Privacy Contact (Thong tin Bo phan bao ve du lieu ca nhan - DPO)**: Dedicated email, phone, and contact point.
11. **Cross-border transfer disclosure (Chuyen du lieu ra nuoc ngoai)**: Whether data leaves Vietnam, destination countries, and safeguards.

## 4. Cookie & Tracking Compliance

- **Pre-consent blocking**: Non-essential tracking scripts (analytics, advertising pixels, behavioral SDKs) should not fire before affirmative consent.
- **Granular categories**: Necessary, Analytics, Marketing/Advertising.
- **Reject / Withdraw parity**: Rejecting non-essential cookies should be as accessible as accepting them.
- **SDK / Third-party transparency**: All embedded third-party scripts must be disclosed in the privacy policy.

## 5. Statutory Deadlines & Operational SLAs

- **72 hours**: Fulfill data subject requests for deletion, restriction, objection, or provision of data (unless otherwise specified by law).
- **72 hours**: Notify the Ministry of Public Security (A05 - Cuc An ninh mang va phong chong toi pham su dung cong nghe cao) upon detecting a personal data breach.
- **60 days**: Submit DPIA (Ho so Danh gia tac dong xu ly du lieu ca nhan) and Cross-Border Transfer Impact Assessment (Ho so Danh gia tac dong chuyen du lieu ra nuoc ngoai) to A05 from the date processing/transfer begins.
