# Record of processing (ROPA): Larkfield Dental Practice (synthetic)

Synthetic practice. Every name, number, date and record is fictional. Portfolio practice document. Not a live ROPA.

## Answer first

Six processing activities. Health data appears in three of them, so each needs a special category condition. Six open gaps. Each gap has an owner and a synthetic due date.

| Item | Synthetic detail |
|---|---|
| Controller | Larkfield Dental Practice Ltd (synthetic) |
| Data lead | Practice Manager (role) |
| Synthetic active patients | 4,200 (synthetic count) |
| Synthetic staff | 22 (synthetic count) |
| Why Article 30 applies | Health data is processed as a core activity. The Article 30(5) exemption does not apply. |
| Review | Every 6 months, and before any new tool goes live. Next review: 30 June 2027 (synthetic date). |

## Summary

| ID | Activity | Lawful basis (Article 6) | Special category condition (Article 9) | Owner | Retention (synthetic rule) |
|---|---|---|---|---|---|
| A1 | Clinical records and appointments | 6(1)(b) contract. 6(1)(c) legal obligation. | 9(2)(h) health care, with DPA 2018 Schedule 1 paragraph 2 | Clinical Director (role) | 11 years after last treatment. Children's records follow NHS guidance. |
| A2 | Appointment reminders by SMS and email | 6(1)(b) contract | 9(2)(h) health care. Reminders relate to care. | Practice Manager (role) | Message logs 90 days |
| A3 | Website enquiries and online booking | 6(1)(b) to reply to an enquiry. 6(1)(a) consent for marketing, under PECR. | Not needed. The form must not ask for health detail. | Practice Manager (role) | 12 months after last enquiry |
| A4 | Payments and receipts | 6(1)(c) legal obligation | Not applicable | Office Manager (role) | 6 years after year end |
| A5 | CCTV at reception and car park | 6(1)(f) legitimate interests | Not applicable | Practice Manager (role) | 30 days, then overwritten |
| A6 | Staff records and payroll | 6(1)(b) contract. 6(1)(c) legal obligation. | Sickness notes: 9(2)(b) employment, with DPA 2018 Schedule 1 paragraph 1 | Office Manager (role) | 6 years after employment ends. Right to work checks 2 years after employment ends. |

## A1. Clinical records and appointments

| Field | Entry |
|---|---|
| Purpose | Provide dental care, book appointments and keep clinical records |
| People | Adult and child patients (synthetic count: 4,200) |
| Data | Name, date of birth, contact details, NHS number (synthetic format), dental history, X-rays, treatment plans, signed consent forms |
| Source | Patient. Referring dentist. NHS claims record (synthetic). |
| Recipients | Treating clinical team. NHS Business Services Authority for NHS claims. Referring practice, only when a referral is made. |
| Processors | Practice management software (synthetic: Example PMS Ltd). Cloud backup (synthetic: Backup Vault Ltd). |
| Transfers | Backups stored in the UK (synthetic). No restricted transfer. |
| Retention | 11 years after last treatment (synthetic rule). Check NHS records guidance before use. |
| Security | Role based access. Screen lock after 5 minutes. Encrypted backups. Paper notes in a locked room. |
| Owner | Clinical Director (role) |
| Gaps and next action | Backup restore test not logged. Next: run and log a restore test by 31 January 2027 (synthetic date). |

## A2. Appointment reminders by SMS and email

| Field | Entry |
|---|---|
| Purpose | Remind patients of booked appointments, to reduce missed visits |
| People | Patients with a booked appointment |
| Data | Name, mobile number, email address, appointment date and time, clinic name |
| Source | Practice management software |
| Recipients | Patient only |
| Processors | SMS provider (synthetic: ChairSide Messaging Ltd). Email provider (synthetic: Mailhollow Ltd). |
| Transfers | SMS provider uses a US sub-processor for delivery logs (synthetic). Safeguard needed: UK Addendum to the EU standard contractual clauses, or equivalent. Not yet signed. |
| Retention | Message logs 90 days (synthetic rule) |
| Security | API keys in a password manager. Log access limited to two roles. Message text contains no treatment names. |
| Owner | Practice Manager (role) |
| Gaps and next action | Transfer safeguard not signed. Next: sign before any change to reminder content or timing. Owner: Practice Manager. |

## A3. Website enquiries and online booking

| Field | Entry |
|---|---|
| Purpose | Answer enquiries and take booking requests |
| People | Website visitors who send a form |
| Data | Name, email or phone number, message text, preferred time |
| Source | Individual |
| Recipients | Reception team |
| Processors | Website host (synthetic: Harbourline Hosting Ltd) |
| Transfers | None known. Host location to be confirmed in writing. |
| Retention | 12 months after last enquiry (synthetic rule) |
| Security | HTTPS only. Form data goes to a restricted inbox. The form does not ask for health detail. |
| Owner | Practice Manager (role) |
| Gaps and next action | Cookie banner not reviewed. Next: review and confirm analytics cookies need consent, by 28 February 2027 (synthetic date). |

## A4. Payments and receipts

| Field | Entry |
|---|---|
| Purpose | Take payment, issue receipts and keep accounts |
| People | Patients and payers |
| Data | Name, amount, date, last four card digits, payment method, invoice number. Full card numbers are never stored. |
| Source | Patient. Card terminal. |
| Recipients | External accountant (synthetic: Ledgerly Accountancy LLP). HMRC where tax applies. |
| Processors | Card payment provider (synthetic: Tillpoint Payments Ltd). Accountant. |
| Transfers | None |
| Retention | 6 years after year end (synthetic rule) |
| Security | Card terminal meets PCI DSS. No card data written down. Accounts files in a restricted folder. |
| Owner | Office Manager (role) |
| Gaps and next action | Data sharing terms with the accountant are not on file. Next: sign and file by 31 January 2027 (synthetic date). |

## A5. CCTV at reception and car park

| Field | Entry |
|---|---|
| Purpose | Protect staff, patients and property. Prevent and investigate crime. |
| People | Staff, patients, visitors and people passing the car park |
| Data | Video images and time stamps. No audio. |
| Source | Three cameras (synthetic): two at reception, one at the car park entrance |
| Recipients | Practice owner. Police only on a formal written request. |
| Processors | Camera maintenance provider (synthetic: Lensworth Security Ltd) |
| Transfers | None |
| Retention | 30 days (synthetic rule), then overwritten |
| Security | Recorder in a locked room. Access log kept. Password protected remote view for owner only. |
| Owner | Practice Manager (role) |
| Gaps and next action | Legitimate interests assessment not written. Car park entrance signage missing. Next: write the assessment and fit signs by 31 January 2027 (synthetic date). |

## A6. Staff records and payroll

| Field | Entry |
|---|---|
| Purpose | Employ staff, pay wages and meet employment law |
| People | Employees, bank staff and job applicants |
| Data | Name, address, bank details, National Insurance number (synthetic format), contract, right to work checks, sickness notes (health data) |
| Source | Staff member. HMRC. Former employer references, with consent. |
| Recipients | HMRC. Pension provider (synthetic: Greenfield Pensions Ltd). |
| Processors | Payroll bureau (synthetic: Keystone Payroll Services Ltd) |
| Transfers | None |
| Retention | 6 years after employment ends (synthetic rule). Right to work checks 2 years after employment ends. |
| Security | Personnel files in a locked cabinet. Payroll portal with two factor sign in. |
| Owner | Office Manager (role) |
| Gaps and next action | Sickness notes sit in a general staff folder. Next: move them to a restricted folder and record the 9(2)(b) condition by 15 January 2027 (synthetic date). |

## Gaps and next actions

| Gap | Activity | Owner | Due (synthetic date) |
|---|---|---|---|
| Backup restore test not logged | A1 | Clinical Director | 31 January 2027 |
| Transfer safeguard with SMS sub-processor not signed | A2 | Practice Manager | Before any change to reminders |
| Cookie banner not reviewed | A3 | Practice Manager | 28 February 2027 |
| Accountant data sharing terms not on file | A4 | Office Manager | 31 January 2027 |
| CCTV legitimate interests assessment not written. Car park signs missing. | A5 | Practice Manager | 31 January 2027 |
| Sickness notes in general staff folder | A6 | Office Manager | 15 January 2027 |

[Back to the data protection pack](Data-Protection-Synthetic-README.md) | [Privacy notice](Privacy-Notice-Synthetic-Dental-Practice.md) | [Breach response plan](Breach-Response-Synthetic-Plan.md)
