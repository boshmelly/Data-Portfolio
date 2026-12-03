# Case 2. NHS patient records under attack

## The kitchen test

Data governance is pantry management. It is ingredient standards and prep rules. AI governance is kitchen rules. It is recipes and quality checks. Governance is the rulebook and oversight. It is not the cooking itself. Bad ingredients spoil any dish.

This case is about patient records. A patient record is the recipe card for a person. It shows what was tested. It shows what was found. It shows what was decided. When the record is lost or cannot be trusted, care stops. A kitchen with no recipe cards cannot serve a single dish.

## The pain

On 3 June 2024 a ransomware attack hit Synnovis. Synnovis runs blood testing and pathology for NHS hospitals and GP services in south-east London. It is a partnership between Guy's and St Thomas' NHS Foundation Trust, King's College Hospital NHS Foundation Trust and SYNLAB. Almost all of its IT systems went down. Blood testing collapsed. Hospitals could not cross-match blood for transfusions.

On 20 June 2024 the attackers published stolen data online. About 400GB was reported to include patient names, NHS numbers, dates of birth and descriptions of blood tests. The data came from an administrative working drive, not the main laboratory database. That distinction matters. It is a governance detail. The working drive held copies with no clear catalogue. Nobody could say quickly whose data was in it.

The same pain shows up in smaller teams. A spreadsheet moves from one person to the next. A report changes hands. Nobody knows which copy is right. Decisions get made on stale data. The team finds out too late. In a hospital, too late means a postponed operation. It means a blood test that never comes back.

## The fix

Synnovis paid no ransom. It obtained a court injunction to stop further use or publication of the stolen data. It reported the incident to the Information Commissioner's Office. It worked with the National Cyber Security Centre, the National Crime Agency and NHS England.

Services came back in stages. Almost all were back by October 2024. Every service available before the attack was restored by December 2024.

The harder fix was working out whose data had been stolen. The stolen data was unstructured, incomplete and fragmented. The forensic review took more than a year. Synnovis finished it and began notifying affected NHS organisations. Notification was due to finish by 21 November 2025. That is about 17 months after the attack.

That delay is the governance lesson. If the records had been catalogued, classified and owned, the review would have been faster. Pantry management is not paperwork for its own sake. It is knowing what you hold, where it sits and who owns it, before the day you need to prove it.

The price of weak basics is public. The Information Commissioner's Office fined Advanced Computer Software Group £3,076,320 in March 2025 after a 2022 ransomware attack that took personal information of 79,404 people. The hackers got in through a customer account with no multi-factor authentication.

NHS England and the Department of Health and Social Care published a Cyber Security Charter for suppliers to the NHS on 15 May 2025. It asks suppliers to keep systems patched, to reach Standards Met in the Data Security and Protection Toolkit, to use multi-factor authentication, to run 24/7 monitoring and logging, to keep immutable backups with tested recovery plans and to report incidents promptly. The Government introduced the Cyber Security and Resilience Bill on 12 November 2025.

## The outcome

The published figures tell the story.

- 10,152 acute outpatient appointments postponed and 1,710 elective procedures postponed at King's College Hospital and Guy's and St Thomas'.
- One patient death. King's College Hospital confirmed in June 2025 that a patient died unexpectedly during the attack and that a long wait for a blood test result, caused by the attack, was one of a number of contributing factors.
- £32.7 million estimated financial impact on Synnovis itself.
- About 32,927 individuals affected at Bedfordshire Hospitals NHS Foundation Trust and about 2,380 records at Mid and South Essex NHS Foundation Trust. Together that is 35,307 verified individuals and records. Other trusts were also affected. No verified overall total has been published.
- Every service available before the attack was restored by December 2024.

These figures come from NHS England, the UK Parliament and the trusts themselves. The £32.7 million is Synnovis's own estimated impact. It is not the total cost to the NHS or to patients. No verified total cost has been published.

Sources:

- NHS England, Synnovis cyber incident questions and answers, last updated 10 November 2025. https://www.england.nhs.uk/synnovis-cyber-incident/questions-and-answers
- UK Parliament, written statement HCWS1046, 12 November 2025. https://questions-statements.parliament.uk/written-statements/detail/2025-11-12/HCWS1046
- Digital Health, Patient death linked to cyber attack on NHS pathology provider, 26 June 2025. https://www.digitalhealth.net/2025/06/patient-dies-as-a-result-of-cyber-attack-on-nhs-pathology-provider/
- Computer Weekly, Synnovis to notify NHS of data breach after nearly 18 months, 12 November 2025. https://www.computerweekly.com/news/366634454/Synnovis-to-notify-NHS-of-data-breach-after-nearly-18-months
- Bedfordshire Hospitals NHS Foundation Trust, Notification Synnovis Cyber Incident, 1 June 2026. https://www.bedfordshirehospitals.nhs.uk/news/notification-synnovis-cyber-incident/
- TEISS, Mid and South Essex NHS Trust impacted by 2024 ransomware attack on Synnovis, June 2026. https://www.teiss.co.uk/news/mid-and-south-essex-nhs-trust-impacted-by-2024-ransomware-attack-on-synnovis-17652
- Infosecurity Magazine, Synnovis Attackers Publish NHS Patient Data Online, June 2024. https://www.infosecurity-magazine.com/news/synnovis-publish-nhs-patient-data/
- NHS England, Cyber security charter for suppliers to the NHS, letter to supplier CEOs, 15 May 2025. https://digital.nhs.uk/cyber-and-data-security/guidance-and-resources/cyber-security-charter-for-suppliers-to-the-nhs/letter-to-ceos-of-suppliers-to-the-nhs
- Information Commissioner's Office, Software provider fined £3m following 2022 ransomware attack, 27 March 2025. https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2025/03/software-provider-fined-3m-following-2022-ransomware-attack/

[Interactive version](index.html)

## What I bring to this

I have done this work in the public sector. I migrated 78,000 records with 95% adoption. Data completeness rose by 30%. Data accuracy rose by 38%. Audit pass rates stayed above 95% at Islington Council. I run a £38M plus capital portfolio at TfL. I assessed an Appian AI tool for hallucination and data leakage risks. I stopped an automated data cleansing pipeline over a UK GDPR PII risk.

The lesson is the same at any size. Clean the ingredients first. Write the recipe down. Check the dish before it leaves the kitchen. A record you cannot find is a record you cannot protect. A record you cannot protect is a risk you cannot price.

## The six cases

- Week 1. AI lineage. [Case 1](../01-ai-lineage/README.md)
- Week 2. NHS patient records. This case.
- Week 3. Data audit.
- Week 4. Pipeline failures.
- Week 5. Return on data governance.
- Week 6. Christmas order gone wrong.

## Author

Ola S. Data and AI governance professional. Email: ola.sewe10@gmail.com. LinkedIn: https://www.linkedin.com/in/ola-s-5129bb379/
