# DPIA example: AI appointment reminders (synthetic)

Support level portfolio practice. Fictional practice, tool, data, figures and decisions. Larkfield Dental Practice (synthetic). Not a live DPIA and not a claim of hands-on DPIA delivery.

## Answer first

The tool needs a DPIA. Approve with conditions. The score may shape reminder timing only. It must not reach clinical decisions, booking access or treatment plans. Signed transfer terms are a condition before go live.

## 1. Screening

| Question | Answer (synthetic) | Why it matters |
|---|---|---|
| New technology? | Yes | AI scoring is new for the practice |
| Health data? | Yes | Appointment records show care |
| Profiling or scoring? | Yes | Each booking gets a no-show score |
| Vulnerable people? | Yes | Patients may be unwell, anxious or disabled |
| Large scale? | Yes | 4,200 active patients (synthetic count) |
| Data sent outside the UK? | Yes | US sub-processor for delivery logs (synthetic) |
| Could it stop people using a service? | Possibly | A high score could lead to fewer reminders or a call first |

Result: DPIA required. Six answers are yes. The seventh is possible.

## 2. Project description

The practice wants to add an AI tool with two functions:

1. Time each reminder to the patient's past reply pattern.
2. Score each booking from 0 to 100 for the chance of a missed visit (synthetic scale). High scores trigger a phone call from reception.

Data used: name, mobile number, email, appointment date and time, past attendance, past reminder replies and the score itself. Appointment type is available in the software, so the rule below must block it.

Vendor: ChairSide Messaging Ltd (synthetic). Data is sent to a US sub-processor for delivery logs (synthetic).

## 3. Necessity and proportionality

Baseline (synthetic): 11% of booked appointments missed each month.
Target (synthetic): 8% within 6 months.

| Option | What it does | Privacy impact | Decision |
|---|---|---|---|
| A. Standard reminders | Fixed reminders, no scoring | Lowest | Keep as fallback |
| B. Timed reminders and attendance score | Uses past attendance and reply pattern only | Medium | Pilot with conditions. Recommended. |
| C. Clinical data in the score | Uses treatment type and clinical notes | High | Rejected. Not necessary and not proportionate. |

Why B: it aims at the same missed visits as C. It avoids clinical data. It can be switched off without losing care.

## 4. Data flow

1. Practice software sends booking data to the tool each night (synthetic schedule).
2. The tool scores each booking and picks a send time.
3. The tool sends the message through the SMS provider.
4. The SMS provider's US sub-processor keeps delivery logs for 90 days (synthetic rule).
5. Replies and delivery status return to the practice software.

## 5. Consultation

Planned, not yet held (synthetic plan):

- A panel of 12 patients (synthetic) to test the wording and the opt-out.
- A staff walkthrough with reception and the Clinical Director.

No consultation outcomes are claimed in this example.

## 6. Risks and safeguards

Likelihood and severity use High, Medium and Low.

| Risk | Likelihood | Severity | Inherent risk | Safeguard | Residual risk |
|---|---|---|---|---|---|
| R1. Score reaches clinical decisions or booking access | Medium | High | High | Score kept in reminder software only. Not shown to clinicians. Written rule for reception. Quarterly check that the score stays out of clinical records. | Low |
| R2. Patient unaware of scoring | Medium | Medium | Medium | Privacy notice section 4 updated. Opt-out in every message. | Low |
| R3. US sub-processor without signed safeguards | Medium | High | High | Signed UK Addendum before go live. Only booking time and first name in the data sent. | Medium until signed, then Low |
| R4. Treatment type shown in a message | Medium | High | High | Message text reads "your dental appointment". Treatment type blocked from the tool. | Low |
| R5. Wrong score penalises a patient | Medium | Low | Low | Score never blocks booking. Patient can ask for a human review. | Low |
| R6. Vendor uses practice data to train its model | Medium | High | High | Contract bans training on practice data. Vendor confirms in writing. | Low |
| R7. Logs kept too long | Low | Medium | Low | 90 day log limit in ROPA activity A2. Checked each quarter. | Low |

## 7. Safeguards list

- No clinical data in the score.
- No treatment type in the score or in the message.
- Score used only for reminder timing and call priority.
- Opt-out in every message and in the privacy notice.
- Signed transfer safeguard before go live.
- Contract bans training on practice data.
- Quarterly review of the score, the logs and the complaints log.

## 8. Residual risk

Residual risk is Low once the transfer safeguard is signed. Until then it is Medium. The practice does not switch on scoring until the condition is met. Reminders can run on option A in the meantime.

## 9. Sign off decision

Decision (synthetic): Approve with conditions.

Conditions:

1. Sign the UK Addendum with the SMS provider. Owner: Practice Manager (role). Due before go live (synthetic).
2. Update privacy notice section 4. Owner: Practice Owner (role). Due 15 April 2027 (synthetic date).
3. Lock treatment type out of the tool and test it. Owner: Clinical Director (role). Due 15 April 2027 (synthetic date).
4. Run the opt-out test with 12 patients (synthetic panel). Owner: Practice Manager (role). Due 30 April 2027 (synthetic date).

Signed off by: Practice Owner (role) and Clinical Director (role). Synthetic sign off date: 31 March 2027.

Next review: 30 June 2027 (synthetic date), or sooner if the tool changes.

[Back to the DPIA support README](DPIA-Synthetic-README.md) | [Data protection pack](../data-protection/Data-Protection-Synthetic-README.md) | [ROPA](../data-protection/ROPA-Synthetic-Register.md)
