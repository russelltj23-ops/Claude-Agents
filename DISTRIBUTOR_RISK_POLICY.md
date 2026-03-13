# Distributor Risk Policy

**Document ID:** DRP-001
**Version:** 2.1
**Effective Date:** 2026-03-13
**Policy Owner:** Chief Risk Officer
**Classification:** Internal — Restricted
**Next Review Date:** 2027-03-13

---

## Table of Contents

1. [Purpose & Scope](#1-purpose--scope)
2. [Risk Classification Framework](#2-risk-classification-framework)
3. [Merchant Onboarding Risk Controls](#3-merchant-onboarding-risk-controls)
4. [Dealer Onboarding Risk Controls](#4-dealer-onboarding-risk-controls)
5. [Due Diligence Procedures](#5-due-diligence-procedures)
6. [Approval Authority Matrix](#6-approval-authority-matrix)
7. [Risk Mitigation Controls](#7-risk-mitigation-controls)
8. [Termination & Off-boarding Triggers](#8-termination--off-boarding-triggers)
9. [Governance & Review Cycle](#9-governance--review-cycle)

---

## 1. Purpose & Scope

### 1.1 Purpose

This Distributor Risk Policy ("Policy") establishes the enterprise risk management framework governing the onboarding, ongoing monitoring, and off-boarding of all external distribution partners who originate or facilitate consumer financial transactions on behalf of the Company. The Policy defines minimum acceptable risk standards, required due diligence procedures, approval authorities, and control mechanisms to protect the Company from credit loss, regulatory sanctions, fraud losses, and reputational harm.

This Policy operationalizes the Company's risk appetite as approved by the Board of Directors and supplements the Enterprise Risk Management Policy, BSA/AML Program, and Consumer Compliance Policy.

### 1.2 Scope

This Policy applies to:

**Covered Distributor Types:**
- **Merchants** — Retail businesses enrolled in the Company's point-of-sale financing, buy-now-pay-later (BNPL), and/or payment processing programs, including e-commerce merchants, brick-and-mortar retailers, home improvement contractors, healthcare providers, and specialty goods/services vendors.
- **Dealers** — Licensed automotive dealerships (franchised and independent), powersports dealers, RV dealers, and marine dealers participating in the Company's indirect auto lending or dealer finance programs.

**Covered Activities:**
- Initial application screening and underwriting
- Activation and program enrollment
- Ongoing performance monitoring
- Risk-based reviews and remediation
- Suspension, restriction, and termination

**Applicable Personnel:** All employees involved in distributor onboarding, underwriting, sales, compliance, risk management, account management, legal, and technology functions.

**Regulatory Basis:** This Policy incorporates requirements under the Bank Secrecy Act (BSA), USA PATRIOT Act, Truth in Lending Act (TILA) / Regulation Z, Equal Credit Opportunity Act (ECOA) / Regulation B, Fair Credit Reporting Act (FCRA), Gramm-Leach-Bliley Act (GLBA), Unfair, Deceptive, or Abusive Acts or Practices (UDAAP) standards under Dodd-Frank, OFAC regulations, and applicable state consumer lending and money transmission statutes.

### 1.3 Policy Hierarchy

This Policy takes precedence over individual program guidelines unless a more restrictive standard applies at the program level. Conflicts between this Policy and program-level guidelines must be escalated to the Chief Risk Officer (CRO) for resolution.

---

## 2. Risk Classification Framework

### 2.1 Tiered Risk Levels

All distributors are assigned a risk tier at onboarding and reassessed at defined review intervals. Risk tier assignment drives due diligence depth, approval authority, reserve requirements, and monitoring intensity.

| Risk Tier | Score Range | Description | Approval Authority |
|-----------|-------------|-------------|-------------------|
| **Low** | 1–30 | Established, well-capitalized distributor with clean compliance history, strong financial performance, and low-risk product/service profile | Senior Credit Analyst |
| **Medium** | 31–55 | Distributors with some adverse indicators, limited operating history, moderate financial risk, or higher-risk product categories | Director of Distributor Risk |
| **High** | 56–75 | Significant risk factors present; enhanced due diligence required; restricted program access until controls are confirmed | VP Credit Risk with CRO notification |
| **Prohibited** | 76+ or categorical | Automatically declined; no exceptions permitted without Board approval | Not applicable |

### 2.2 Risk Scoring Criteria

The overall risk score is computed as a weighted composite of the following dimensions:

#### 2.2.1 Financial Risk (Weight: 30%)

| Factor | Scoring Criteria | Max Points |
|--------|-----------------|------------|
| Time in business | <1 yr = 20; 1–2 yr = 15; 2–5 yr = 8; 5+ yr = 0 | 20 |
| Annual revenue | <$250K = 15; $250K–$1M = 10; $1M–$5M = 5; $5M+ = 0 | 15 |
| Credit score (primary owner / D&B Paydex) | <580/40 = 15; 580–650/40–60 = 10; 651–720/61–74 = 5; 720+/75+ = 0 | 15 |
| Debt-to-equity ratio | >4:1 = 10; 2:1–4:1 = 6; 1:1–2:1 = 3; <1:1 = 0 | 10 |

#### 2.2.2 Compliance & Regulatory Risk (Weight: 25%)

| Factor | Scoring Criteria | Max Points |
|--------|-----------------|------------|
| OFAC/sanctions match | Any match = Prohibited | — |
| BSA/AML prior violations | Yes = 20; Under investigation = 25; No = 0 | 25 |
| State licensing gaps | Missing required license = 15; Expired = 10; Current = 0 | 15 |
| Prior regulatory actions | Consent order/fine = 10; Informal action = 5; None = 0 | 10 |
| Consumer complaint history | >5 per $1M volume = 8; 2–5 = 4; <2 = 0 | 8 |

#### 2.2.3 Operational & Fraud Risk (Weight: 25%)

| Factor | Scoring Criteria | Max Points |
|--------|-----------------|------------|
| Chargeback / dispute rate | >2% = 20; 1–2% = 12; 0.5–1% = 5; <0.5% = 0 | 20 |
| Fraud score (3rd-party) | High = 15; Medium = 8; Low = 0 | 15 |
| Prior termination by processor/lender | Yes = 15; Unknown = 8; No = 0 | 15 |
| Cybersecurity posture | PCI non-compliant = 10; Unknown = 6; Compliant = 0 | 10 |

#### 2.2.4 Business Model & Reputational Risk (Weight: 20%)

| Factor | Scoring Criteria | Max Points |
|--------|-----------------|------------|
| Industry / MCC risk category | Prohibited = Auto-decline; High = 15; Medium = 8; Low = 0 | 15 |
| Adverse media hits | Significant = 15; Minor = 8; None = 0 | 15 |
| Beneficial ownership opacity | >2 layers of holding companies without disclosure = 12; Single layer = 6; Transparent = 0 | 12 |
| Online reviews / BBB rating | F/1 star = 8; D/2 star = 5; C/3 star = 2; B+/4+ = 0 | 8 |

### 2.3 Categorical Prohibitions (Automatic Decline)

Regardless of score, the following conditions result in automatic Prohibited classification:

- Any confirmed OFAC/SDN list match for entity, owner, or controlling party
- Any entity on the FinCEN 314(a) list
- Prior conviction for financial crimes (fraud, money laundering, embezzlement) for any UBO >10% ownership
- Prior termination for cause from a card network (Visa, Mastercard MATCH list)
- Business operating without required state or federal licenses in its primary jurisdiction
- Entity domiciled in FATF high-risk or non-cooperative jurisdiction without approved exception
- Any entity that has filed for bankruptcy protection within the preceding 24 months without confirmed emergence and audited financials

---

## 3. Merchant Onboarding Risk Controls

### 3.1 Know Your Business (KYB) Requirements

All merchant applicants must provide the following documentation. No account activation may occur until KYB is verified to the satisfaction of the Compliance team.

#### 3.1.1 Required Entity Documentation

**All Business Types:**
- Articles of incorporation, articles of organization, or equivalent formation documents filed with the relevant state authority
- Current Certificate of Good Standing (issued within 90 days)
- Federal Employer Identification Number (EIN) and IRS SS-4 confirmation letter
- Primary business bank account statements (3 months minimum, 6 months for Medium/High risk)
- Business license(s) applicable to the merchant's primary trade
- Executed Merchant Agreement and all program addenda

**Corporations and LLCs:**
- List of all officers, directors, and members holding 10% or greater ownership interest, with full legal names, dates of birth, and SSNs/ITINs
- Corporate resolution or operating agreement authorizing the signatory to bind the entity

**Sole Proprietors:**
- Government-issued photo ID (unexpired)
- DBA registration where applicable

#### 3.1.2 Business Verification

The Onboarding Operations team must confirm:
- Active registration in the state of primary operations via Secretary of State database (automated lookup required)
- Physical business address exists and is not a virtual mailbox, P.O. box, or registered agent address without a corresponding verified brick-and-mortar or confirmed e-commerce operation
- Business phone number is operational and matches business name (via CNAM/STIR-SHAKEN verification)
- Domain registration date aligns with stated time in business (newly registered domains with old stated TIB are a High-Risk flag)
- MCC code assignment by an independent analyst based on SIC code and primary revenue description (merchant self-report of MCC is not accepted)

### 3.2 KYC / Beneficial Ownership (UBO) Requirements

Consistent with FinCEN's Customer Due Diligence Rule (31 CFR § 1010.230), the Company must identify and verify:

- Each individual who directly or indirectly owns 25% or more of the legal entity (equity prong)
- One individual who controls the legal entity (control prong), typically the CEO, President, or Managing Member

For **Medium and High risk** merchants, the beneficial ownership threshold is reduced to **10%** ownership.

#### 3.2.1 Identity Verification Requirements

- Government-issued photo ID (passport, driver's license, or state ID — not expired)
- Full legal name, date of birth, residential address, and SSN/ITIN
- Identity verified through automated identity verification (IDV) platform with liveness check and document authenticity scoring
- Minimum IDV confidence score: 85 (Low risk), 90 (Medium risk), 95 (High risk)
- Any IDV score below threshold triggers manual review and Enhanced Due Diligence (EDD)

#### 3.2.2 Synthetic Identity Red Flags

The following combination of signals triggers mandatory EDD and fraud referral:
- SSN issued after stated date of birth
- SSN associated with a deceased individual (SSNVS / credit bureau death indicator)
- SSN associated with multiple conflicting names or addresses in the 24 months prior
- Identity document metadata inconsistencies (font, micro-printing, machine-readable zone errors)
- Velocity alerts: same SSN or EIN used in 3+ applications across any channel in 30 days

### 3.3 Financial Underwriting Criteria

#### 3.3.1 Revenue and Stability Thresholds

| Program | Minimum Annual Revenue | Minimum Time in Business | Minimum Owner FICO |
|---------|----------------------|--------------------------|-------------------|
| Point-of-Sale Financing (POS) | $500,000 | 2 years | 640 |
| BNPL / Deferred Interest | $1,000,000 | 2 years | 660 |
| Payment Processing (Tier 1 limits) | $250,000 | 1 year | 600 |
| Payment Processing (Tier 2 limits) | No minimum | 6 months | 580 with EDD |

Exceptions to the above thresholds require Director of Distributor Risk approval and documentation of compensating factors.

#### 3.3.2 Bank Statement Analysis

- Minimum 3 months of primary business checking account statements required; 6 months preferred
- Average daily balance must meet or exceed the lesser of $10,000 or 5% of requested monthly processing volume
- No more than 3 non-sufficient funds (NSF) or returned items in the review period
- Statement must show regular, recurring credit activity consistent with the stated business type
- Unexplained large cash deposits (>$10,000 single transaction) require documentation and may trigger BSA/AML review
- Statements must be obtained directly from the financial institution or through a permissioned bank data aggregator (Plaid, Finicity, or equivalent); PDF-only submissions from applicants without institutional confirmation are not accepted for Medium/High risk tiers

#### 3.3.3 Credit Review

- Personal credit pull (with consent) on each UBO ≥25% (or ≥10% for Medium/High risk)
- Business credit report (D&B, Experian Business, or Equifax Business) required
- Derogatory factors that require documented review:
  - Any open tax liens (federal or state) over $5,000
  - Judgment(s) pending or satisfied within 36 months
  - Collections accounts over $2,500 open or within 24 months
  - Prior bankruptcy discharged within 7 years (within 24 months = Prohibited)

### 3.4 Payment Processing Risk Controls

#### 3.4.1 Chargeback and Dispute Limits

| Threshold | Action |
|-----------|--------|
| Chargeback ratio >0.5% (by count) | Monitoring alert; account management outreach within 5 business days |
| Chargeback ratio >1.0% | Formal Remediation Plan required within 15 days; reserve funding may be imposed |
| Chargeback ratio >1.5% | Processing limits reduced 25%; escalation to VP Credit Risk |
| Chargeback ratio >2.0% | Immediate suspension pending review; Visa/Mastercard notification obligations reviewed |
| Fraud-to-sales ratio >0.1% | EDD trigger; potential placement on monitoring program |

These thresholds align with Visa's and Mastercard's chargeback monitoring program (VDMP/VFMP and MDMP) entry criteria. Breaching card network thresholds triggers mandatory notification to the relevant network.

#### 3.4.2 Fraud Scoring and Transaction Controls

- All transactions must pass through the Company's real-time fraud scoring engine (minimum score threshold defined at program level)
- Velocity controls are enforced at transaction, daily, and monthly levels; adjustments to default limits require Risk Officer sign-off
- Card-not-present (CNP) transactions require 3DS2 authentication for all transactions above $50 unless merchant is on the CNP exemption list (requires annual review)
- Device fingerprinting and IP geolocation are mandatory for all e-commerce merchants
- Merchants with fraud scores in the top quartile of their MCC peer group are auto-enrolled in enhanced monitoring

#### 3.4.3 Velocity and Exposure Limits

| Risk Tier | Default Monthly Processing Limit | Maximum Daily Limit | Manual Override Authority |
|-----------|--------------------------------|--------------------|--------------------------|
| Low | $500,000 | $50,000 | Senior Credit Analyst |
| Medium | $250,000 | $25,000 | Director of Distributor Risk |
| High | $100,000 | $10,000 | VP Credit Risk |

### 3.5 Retail Finance Controls

#### 3.5.1 Consumer Lending Regulatory Compliance

Merchants participating in the Company's retail finance program are distribution partners for consumer credit and must comply with all applicable federal and state lending regulations. The Company, as lender or servicer, retains regulatory responsibility; however, merchant conduct that creates regulatory exposure triggers immediate remediation.

**TILA / Regulation Z:**
- Merchants may not quote rates, terms, or APRs to consumers except through Company-approved materials with accurate, compliant disclosures
- "0% financing" promotions must include accurate deferred interest disclosures as required by 12 CFR § 1026.16(h)
- No split-transaction or packaging of fees to circumvent APR disclosure requirements

**UDAAP (Dodd-Frank § 1031):**
- Merchants may not misrepresent financing terms, total cost of credit, or payment obligations
- Sales staff scripts related to financing must be reviewed and approved by the Company Compliance team annually
- Consumer complaint intake must be addressed within 5 business days; complaints alleging predatory or deceptive practices must be escalated to the Company's Compliance team within 24 hours

**ECOA / Regulation B:**
- Merchants may not direct applicants based on race, gender, national origin, or any protected characteristic
- No steering of applicants to higher-cost products based on protected class characteristics
- Adverse action notices must be delivered in compliance with Regulation B timeframes; merchant-level training is required and documented

**State Licensing:**
- For retail finance programs in states that require a lender or sales finance company license at the point of sale, merchant compliance certificates or license documentation must be on file
- States with broker/arranger licensing requirements (e.g., California Financing Law) must have confirmed coverage under the Company's license or hold their own license

#### 3.5.2 Merchant Training Requirements

- All merchants enrolled in the retail finance program must complete the Company's Merchant Compliance Training curriculum (online, approximately 2 hours) prior to activation
- Retraining required: annually, upon material change to program terms, or upon identification of a compliance violation
- Training completion records must be retained for a minimum of 5 years

### 3.6 Prohibited Merchant Categories

The following merchant category codes (MCCs) and business types are prohibited from enrollment in any Company program. This list is subject to revision; the current version is maintained by the Compliance team.

| MCC Code(s) | Category | Reason for Prohibition |
|-------------|----------|----------------------|
| 5912, 5122 | Drug stores / pharmaceutical wholesalers (unregulated) | Potential controlled substance sales; high chargeback risk |
| 7995 | Gambling / betting establishments | High regulatory and money laundering risk |
| 5993 | Tobacco / cigar stores | Age-verification and compliance complexity |
| 6211 | Security brokers / dealers | Requires SEC/FINRA licenses not verifiable in our framework |
| 6012, 6051 | Financial services / non-bank money transfer | Competitive conflict; regulatory overlap |
| 5999 | Miscellaneous retail (without approved category) | Insufficient specificity; requires category re-classification |
| 7273 | Dating / escort services | Reputational risk; high fraud and chargeback rates |
| 5967 | Direct marketing — inbound teleservices | Extremely high chargeback and fraud rates |
| 7801, 7802 | Licensed casinos and gambling | Prohibited under federal banking guidelines |
| 9999 | Unclassified / unassigned | Must be reclassified before enrollment |
| Any MCC | Businesses with primary revenue from adult content | Reputational risk; payment network restrictions |
| Any MCC | Businesses primarily selling firearms, ammunition, or silencers | Heightened regulatory risk; network restrictions |
| Any MCC | Pyramid scheme / multi-level marketing (unless approved) | Fraud and regulatory risk |
| Any MCC | Businesses under active federal or state criminal investigation | Compliance and financial risk |

---

## 4. Dealer Onboarding Risk Controls

### 4.1 Dealer Licensing and Franchise Requirements

#### 4.1.1 Required Licensing Documentation

All dealer applicants must provide:
- State-issued dealer license (current and not expired) from the primary state of operations and all states in which the dealer offers vehicles financed through the Company
- DMV or equivalent agency confirmation of license status (automated API lookup preferred; manual verification acceptable)
- Franchised dealers: Executed franchise agreement with OEM (or franchise disclosure document) confirming current franchise status; franchise termination letters are a Prohibited trigger
- Independent dealers: Surety bond confirmation at the statutory minimum for the state(s) of operation, naming the Company as additional obligee where permitted

#### 4.1.2 Dealer Principal and Key Personnel

- All dealer principals (≥25% ownership, or ≥10% for Medium/High risk tiers) subject to KYC per Section 3.2
- General Manager and Finance & Insurance (F&I) Manager must be disclosed and screened against OFAC, relevant state exclusion lists, and adverse media databases
- Prior history of dealer license revocation, suspension, or voluntary surrender in any state is a High-Risk flag; revocation within 5 years for cause is a Prohibited trigger

#### 4.1.3 Facility Verification

- Physical lot inspection or third-party verification report required for all new dealer relationships
- Inspection must confirm: active inventory present, business signage consistent with dealer name, operating hours consistent with application, no signs of straw dealer arrangement
- Virtual inspections acceptable for renewal only (with prior year in-person inspection on file)

### 4.2 Financial Health Checks

#### 4.2.1 Financial Statement Review

| Dealer Type | Required Financials | Minimum Thresholds |
|------------|--------------------|--------------------|
| Franchised (revenue >$10M) | Audited or reviewed statements, 2 years | Positive net worth; current ratio ≥1.2; net loss no more than one year in review period |
| Franchised (revenue <$10M) | Compiled or tax returns, 2 years | Positive net worth; no liabilities >120% of assets |
| Independent (revenue >$5M) | Reviewed statements or tax returns, 2 years | Positive net worth; current ratio ≥1.0 |
| Independent (revenue <$5M) | Tax returns, 2 years | No negative net worth; documented explanation for any net loss year |

#### 4.2.2 Dun & Bradstreet / Commercial Credit

- D&B Paydex score minimum: 60 (Low risk), with scores 40–59 triggering Medium classification and scores below 40 triggering High classification or decline
- D&B Financial Stress Score and CFPB Commercial Lending Data used as supplementary signals
- Outstanding tax liens, judgments, or UCC filings against the dealer's assets must be documented and assessed for impact on borrowing capacity and financial stability

#### 4.2.3 Floor Plan Utilization

For dealers with active floor plan credit lines (through any lender):
- Floor plan provider reference check required; must confirm account is current with no curtailments in the 12 months prior to application
- Floor plan utilization rate above 95% for more than 90 consecutive days is a High-Risk flag
- Outstanding floor plan balance as a percentage of inventory value must be reviewed; floor plan balance exceeding 110% of stated inventory value triggers immediate EDD
- Rapid inventory turnover without corresponding sales documentation may indicate floor plan fraud; refer to Fraud team for investigation

### 4.3 Compliance Checks

#### 4.3.1 OFAC and Sanctions Screening

- Entity, all UBOs, General Manager, and F&I Manager screened against:
  - OFAC SDN List
  - OFAC Sectoral Sanctions Identifications (SSI) List
  - EU Consolidated Sanctions List
  - HM Treasury UK Sanctions List
  - FinCEN 314(a) List (where applicable)
- Screening performed at onboarding and on an ongoing basis (minimum monthly for active dealers)
- Any potential match is frozen pending Compliance review; no advance or funding occurs during review period
- True positive OFAC match = immediate Prohibited classification and SAR filing consideration

#### 4.3.2 BSA/AML Program

- Dealers are treated as third-party originators under the Company's BSA/AML program
- Customer Identification Program (CIP) obligations for underlying consumer borrowers are the Company's responsibility; dealers must contractually represent that they will provide accurate, complete borrower information
- Dealer cash transactions: any dealer deposit or cash payment to the Company exceeding $10,000 requires CTR-equivalent documentation
- Red flags for dealer-level money laundering:
  - Unusual concentration of applications from a single geographic area inconsistent with dealer's location
  - Borrower addresses consistently differing from dealer's market area
  - Multiple loan applications submitted within hours for identical loan amounts
  - Vehicle purchase prices inconsistent with market values (significantly over or under)
- Suspicious activity referrals from the Dealer Management team to BSA/AML Compliance team must be submitted within 24 hours of discovery

#### 4.3.3 State Dealer Licensing Compliance

- Active dealer license must be on file for each state in which the dealer submits applications to the Company
- License expiration within 60 days triggers renewal notification; expired license results in funding suspension until renewed license is confirmed
- The Compliance team maintains a state licensing matrix updated annually (or upon state regulatory change) confirming which states require dealer licensing for indirect auto lending activity

### 4.4 Portfolio Performance Thresholds

#### 4.4.1 Delinquency and Loss Metrics

The following portfolio-level metrics are monitored monthly for each active dealer with ≥10 outstanding loans:

| Metric | Warning Threshold | Action Threshold | Response |
|--------|------------------|-----------------|----------|
| 30+ day delinquency rate | >8% | >12% | Warning letter / Enhanced monitoring | Funding restriction |
| 60+ day delinquency rate | >4% | >7% | Formal Review | Funding suspension |
| Net charge-off rate (annualized) | >3% | >5% | Credit limit reduction | Program termination review |
| Repossession rate | >4% | >7% | Portfolio review | Funding suspension |
| Voluntary surrender rate | >2% | >4% | Consumer complaint review | Compliance investigation |

#### 4.4.2 Advance Rate Controls

- Maximum advance rate (loan amount as % of NADA/Black Book wholesale value) by risk tier:
  - Low: 115% ACV
  - Medium: 105% ACV
  - High: 95% ACV
- Any application requesting advance above tier maximum requires VP Credit Risk approval
- Pattern of applications consistently at or above maximum advance rate is a dealer fraud indicator (see Risk Register)
- LTV at origination must be captured and tracked; portfolio-level weighted average LTV reviewed quarterly

#### 4.4.3 Residual Value and Collateral Risk

- Vehicle age limits: Model year restrictions apply by loan term (e.g., vehicles more than 8 model years old are ineligible for 72-month terms)
- Mileage limits enforced at origination and verified against CarFax/AutoCheck
- Title verification: clear title must be confirmed within 30 days of funding; perfected lien position required
- Mileage discrepancy >25% between stated and reported triggers fraud review and funding hold on deal
- For high-balance loans (>$40,000), independent appraisal or auction company confirmation of value required

### 4.5 Geographic and Concentration Risk Limits

- Single dealer concentration limit: no individual dealer may represent more than 15% of total outstanding auto loan portfolio by unit count or 10% by outstanding principal balance
- Single dealer group (common ownership) concentration limit: 25% by unit count or 20% by balance
- Geographic concentration: any single metropolitan statistical area (MSA) exceeding 20% of portfolio requires CRO notification and Board Risk Committee reporting
- State-level concentration: any single state exceeding 30% of portfolio triggers concentration risk review and potential origination limits in that state
- Concentration reports are produced monthly by Portfolio Analytics and reviewed by the Portfolio Risk Committee

### 4.6 Prohibited Dealer Types

The following dealer types are not eligible for the Company's programs regardless of other factors:

- Dealers whose license has been revoked or suspended within the preceding 60 months for consumer protection violations, title fraud, odometer fraud, or misrepresentation
- "Curbstoner" operations (unlicensed individuals selling vehicles as a business)
- Buy-here-pay-here (BHPH) dealers offering in-house financing on terms that conflict with the Company's consumer compliance standards (BHPH dealers may be enrolled with additional controls subject to program-level guidelines)
- Dealers primarily selling salvage-title, rebuilt-title, or "lemon law" buyback vehicles as undisclosed
- Dealers with open or pending state attorney general actions related to consumer fraud
- Dealers controlled by individuals on state or federal exclusion lists
- Dealers whose primary financing activity is subprime origination with advance rates consistently above 130% ACV (indicative of predatory or fraudulent practices)
- Rental car fleet liquidators operating as retail dealers without appropriate dealer licensure

---

## 5. Due Diligence Procedures

### 5.1 Initial Screening Checklist

The following checklist must be completed and documented in the Company's distributor management system (DMS) before any application proceeds to underwriting:

#### 5.1.1 Pre-Screening (Automated — within 1 business day of application submission)

- [ ] OFAC / SDN screening — entity name, all UBO names (exact and fuzzy match)
- [ ] FinCEN 314(a) batch file match
- [ ] MATCH / TMF list check (merchants only)
- [ ] MCC / business category verification
- [ ] State license lookup (automated API where available)
- [ ] Fraud velocity check — SSN / EIN / IP / device repeat application screening
- [ ] Adverse media scan — automated (Google News API, Dow Jones Risk & Compliance, or equivalent)
- [ ] Bankruptcy public records check

#### 5.1.2 Standard Due Diligence (Manual — within 3 business days of pre-screening pass)

- [ ] KYB documentation review and verification
- [ ] UBO identification and KYC verification (IDV platform)
- [ ] Financial document review (bank statements, financials, tax returns)
- [ ] Credit report review (consumer and business)
- [ ] Physical address verification
- [ ] Reference checks (prior processing relationships, floor plan lenders — dealers)
- [ ] Site inspection scheduling and completion (dealers) or digital storefront review (e-commerce merchants)
- [ ] Risk score calculation and tier assignment
- [ ] Approval authority sign-off per Section 6

### 5.2 Enhanced Due Diligence (EDD) Triggers

EDD is mandatory when any of the following conditions are present:

**Identity and Ownership:**
- UBO identification reveals complex ownership structure with 3+ layers of entities or offshore holding companies
- Any beneficial owner is a non-US citizen without US residency
- IDV confidence score below tier threshold (see Section 3.2.1)
- Synthetic identity red flags (see Section 3.2.2)

**Financial:**
- Time in business less than 12 months
- Revenue growth >200% year-over-year without documented explanation
- Significant discrepancy (>25%) between stated revenue and bank statement deposits
- Net loss in both years under review without forward plan
- Any derogatory credit factor (see Section 3.3.3)

**Operational:**
- Prior termination from a payment processor, indirect lender, or financial institution
- Prior chargeback or fraud rate exceeding any threshold in Section 3.4.1
- MATCH list hit (even if outside Visa/MC lookback window)

**Compliance:**
- Any adverse media result, regardless of severity
- Open or prior regulatory investigation or action
- Consumer complaints on BBB, CFPB complaint database, or state AG records
- Dealer: floor plan curtailment in the preceding 24 months

**EDD Requirements:**
- Senior Compliance Officer must be assigned to the file
- Enhanced financial document review (6 months bank statements, 3 years tax returns)
- Personal interview with dealer principal or merchant owner (in-person or video-verified)
- On-site inspection (not virtual)
- Legal entity structure diagram with documented UBO certifications
- Written EDD memorandum with finding and approval recommendation
- VP Credit Risk or higher approval required

### 5.3 Ongoing Monitoring Cadence

#### 5.3.1 Automated / Continuous Monitoring

- OFAC and sanctions screening: real-time against transaction data; batch re-screen of all active distributors monthly
- Fraud scoring on all transactions: real-time
- Chargeback ratio monitoring: daily calculation; automated alerts at threshold entry points
- Dealer portfolio metrics: daily delinquency and payment status updates from servicing system; dealer-level dashboards updated nightly

#### 5.3.2 Monthly Reviews

- Merchant: chargeback and dispute rate review for all active merchants; auto-escalation for threshold breaches
- Dealer: delinquency rate, charge-off rate, and new origination volume review for dealers with ≥10 outstanding loans
- Adverse media re-scan for all High-risk distributors
- License expiration calendar review

#### 5.3.3 Quarterly Reviews

- Financial health re-assessment for all Medium and High risk distributors (updated bank statements or financial reports)
- Concentration risk portfolio analysis
- Advance rate distribution and outlier analysis (dealers)
- Consumer complaint trend analysis by distributor
- Floor plan status check for dealer relationships

#### 5.3.4 Annual Reviews

- Full file refresh for all Low risk distributors (re-execute KYB, KYC, credit, and financial review)
- Full file refresh for Medium and High risk distributors at 6-month interval (semi-annual)
- Updated site inspection or virtual inspection (dealers)
- Risk tier re-evaluation and score recalculation
- Merchant compliance training renewal confirmation
- Insurance and bonding documentation update

### 5.4 Adverse Media and Watchlist Screening

- Adverse media screening uses a combination of automated tools (Dow Jones Risk & Compliance, LexisNexis Bridger, or equivalent) and analyst-driven Google News searches
- Screening scope: entity name, trade name(s), all UBOs ≥10%, key executive officers, and associated entities disclosed in the application
- Search terms include: "[Name] fraud," "[Name] lawsuit," "[Name] investigation," "[Name] bankruptcy," "[Name] license revoked"
- Analysts classify adverse media hits as:
  - **Category A (Severe):** Criminal conviction, active federal/state criminal indictment, regulatory enforcement action resulting in license revocation → Immediate escalation to Compliance; potential Prohibited reclassification
  - **Category B (Significant):** Pending civil litigation alleging fraud or consumer harm, CFPB/FTC/state AG investigation → EDD trigger; VP Credit Risk notification
  - **Category C (Minor):** Consumer complaints, civil disputes unrelated to financial services, negative press without regulatory or legal action → Documented in file; no immediate action required; monitor for escalation
- All adverse media findings must be documented in DMS with analyst notes and disposition within 2 business days of identification

---

## 6. Approval Authority Matrix

### 6.1 New Distributor Approval

| Risk Tier | Required Approver | Backup Approver | Documentation Required |
|-----------|------------------|-----------------|----------------------|
| Low | Senior Credit Analyst | Director, Distributor Risk | Standard DD checklist; signed approval memo |
| Medium | Director, Distributor Risk | VP Credit Risk | EDD checklist or waiver; documented compensating factors |
| High | VP Credit Risk | CRO | Full EDD memo; personal interview documentation; CRO notification letter |
| Prohibited — Exception Request | Board of Directors (by resolution) | N/A | Full DD package; Legal opinion; CRO recommendation memo |

### 6.2 Program Limit Modifications

| Change Type | Required Approver | Conditions |
|-------------|------------------|------------|
| Monthly processing limit increase ≤25% within tier | Senior Credit Analyst | Performance review supporting increase |
| Monthly processing limit increase >25% within tier | Director, Distributor Risk | 6-month performance review; updated financials |
| Risk tier downgrade (Low → Medium or Medium → High) | Director, Distributor Risk | Written rationale; notification to account management |
| Risk tier upgrade (High → Medium or Medium → Low) | VP Credit Risk | 12 months of clean performance; updated full DD review |
| Reserve requirement waiver or reduction | VP Credit Risk | Written justification; compensating controls documented |
| Advance rate exception (above tier maximum) | VP Credit Risk | Per-deal documentation; CRO notification if pattern |

### 6.3 Exceptions and Waivers

- All exceptions to this Policy must be documented using the Exception Request Form (ERF-001) and submitted to the Risk Policy Committee
- Exception documentation must include: nature of the exception, business justification, compensating controls, term of exception (max 12 months), and approver sign-off
- Exceptions are tracked in the Policy Exception Log maintained by the Chief Risk Officer's office
- Exception log is reviewed quarterly by the Risk Policy Committee and reported to the Board Risk Committee semi-annually
- No exception may be granted to override OFAC/sanctions matches or categorical prohibitions without Board resolution

### 6.4 Conflict of Interest Recusals

- Any approver with a financial, personal, or business relationship with the applicant must recuse themselves and the application must be assigned to the next approval authority in the hierarchy
- Recusals must be documented in DMS at the time of recusal
- Pattern of recusals by a single approver for a single distributor relationship is a governance red flag subject to Internal Audit review

---

## 7. Risk Mitigation Controls

### 7.1 Contractual Protections

#### 7.1.1 Core Agreement Requirements

All distributor agreements must include the following provisions, reviewed and approved by the Legal department:

- **Representations and warranties:** Distributor represents ongoing compliance with applicable law, accuracy of application information, maintenance of required licenses, and absence of exclusion list matches
- **Indemnification:** Distributor indemnifies the Company for losses arising from distributor's breach, fraud, regulatory violation, or consumer harm caused by distributor conduct
- **Clawback provisions:** Company's right to deduct from reserves, holdbacks, or future payments amounts attributable to chargebacks, fraudulent transactions, regulatory fines arising from distributor conduct, or breaches of representations
- **Audit rights:** Company's right to audit distributor's records, systems, and premises with reasonable notice (24 hours for standard; immediate for cause) to verify compliance with program requirements
- **Data security obligations:** Distributor must maintain PCI DSS compliance (where applicable), notify the Company within 24 hours of any suspected data breach affecting Company data or customer data, and cooperate fully in any breach investigation
- **Change of control:** Distributor must notify Company 30 days in advance of any change of ownership, merger, acquisition, or material change in senior management; change of control triggers a new onboarding review
- **Survival clause:** Indemnification, clawback, and audit right provisions survive termination of the agreement

#### 7.1.2 Dealer-Specific Provisions

- Dealer must represent and warrant accuracy of all vehicle information submitted in connection with loan applications, including vehicle identification number (VIN), mileage, title status, and vehicle condition
- Dealer warranty of title: dealer represents that vehicle title is free and clear of undisclosed liens and that dealer has the legal right to convey title
- Recourse and non-recourse elections documented per program and per tier; recourse obligation triggers specified in program addendum
- Chargeback of financed amount to dealer for any loan found to be procured by dealer fraud, misrepresentation, or straw-buyer facilitation, regardless of non-recourse designation

### 7.2 Reserve and Holdback Requirements

| Risk Tier | Merchant Reserve | Dealer Reserve (Recourse) | Dealer Reserve (Non-Recourse) |
|-----------|-----------------|--------------------------|------------------------------|
| Low | 0% (no reserve) | 1.0% of funded balance | 0% |
| Medium | 5% of monthly processing volume (rolling) | 2.5% of funded balance | 0.5% of funded balance |
| High | 10% of monthly processing volume (rolling) | 5.0% of funded balance | 1.5% of funded balance |

- Rolling reserves are calculated on a 180-day basis; funds held for 180 days post-transaction are released if no chargeback or claim is pending
- Reserve accounts are maintained in segregated accounts; reserves are not commingled with operating funds
- Reserve drawdown conditions: chargeback settlement, fraud reimbursement, indemnification claims, regulatory fines attributable to distributor
- Reserve deficiency (balance below required level) must be remedied within 10 business days; failure to fund triggers processing/funding suspension

### 7.3 Insurance and Bonding Requirements

#### 7.3.1 Merchant Insurance

| Coverage Type | Minimum Limit | Required For |
|--------------|--------------|-------------|
| Commercial General Liability | $1,000,000 per occurrence / $2,000,000 aggregate | All merchants |
| Cyber Liability / Data Breach | $1,000,000 per occurrence | E-commerce and any merchant storing payment data |
| Errors & Omissions | $500,000 per claim | Merchants in professional services categories |
| Workers' Compensation | Statutory minimums | Any merchant with employees |

#### 7.3.2 Dealer Insurance

| Coverage Type | Minimum Limit | Required For |
|--------------|--------------|-------------|
| Garage Liability | $1,000,000 per occurrence | All dealers |
| Garage Keepers Legal Liability | $300,000 | All dealers with service operations |
| Commercial General Liability | $1,000,000 / $2,000,000 aggregate | All dealers |
| Dealer Bond / Surety Bond | State statutory minimum (minimum $25,000) | All dealers |
| Errors & Omissions (F&I) | $500,000 per claim | Dealers with active F&I office |

- The Company must be named as an additional insured on all liability policies
- Certificates of Insurance (COI) must be renewed annually and on file in DMS
- Lapse in required insurance is a High-Risk flag and funding/processing suspension trigger

### 7.4 Program Limits and Exposure Caps

- **Single Merchant Exposure Cap:** Maximum outstanding retail finance portfolio attributable to any single merchant is the lesser of $10,000,000 or 5% of total retail finance portfolio
- **Single Dealer Exposure Cap:** Maximum outstanding auto loan portfolio attributable to any single dealer is the lesser of $25,000,000 or 10% of total auto loan portfolio
- **Single Dealer Group Exposure Cap:** Maximum exposure to a single dealer group (common ownership) is 15% of total auto loan portfolio
- Exposure approaching 75% of cap triggers senior management notification; approaching 90% triggers mandatory review and potential origination slowdown
- Caps may be modified by the Board Risk Committee based on annual portfolio review; interim cap modifications require CRO and CFO approval

---

## 8. Termination & Off-boarding Triggers

### 8.1 Automatic Termination Events

The following events result in immediate suspension and mandatory termination without discretion:

**Both Merchants and Dealers:**
- Confirmed OFAC / SDN list match for entity or any UBO
- Criminal conviction of any UBO or key officer for financial crimes, fraud, or money laundering
- State or federal license revocation for cause
- Filing for Chapter 7 bankruptcy liquidation (Chapter 11 reorganization triggers suspension and review, not automatic termination)
- Confirmed participation in money laundering scheme (SAR filed with FinCEN)
- Material misrepresentation on the application or in ongoing reporting that would have changed the risk tier or approval decision

**Merchants Only:**
- Placement on Visa MATCH list or Mastercard TMF
- Chargeback ratio exceeding 3.0% for 2 consecutive months
- Confirmed payment fraud scheme involving the merchant
- Discovery of prohibited business activity (including any MCC violation)

**Dealers Only:**
- Floor plan lender terminates the dealer's floor plan for cause
- State dealer license suspension or revocation
- Discovery of title fraud, odometer fraud, or straw-buyer scheme facilitated by the dealer
- Portfolio delinquency exceeding 15% (60+ days) for 3 consecutive months with no improvement plan

### 8.2 Discretionary Termination Criteria

The following conditions may lead to termination at the Company's discretion following a review process. The review must be documented and approved by the VP Credit Risk or higher:

- Sustained deterioration of portfolio performance without responsive remediation
- Repeated violations of program guidelines or compliance training requirements
- Adverse media coverage that creates material reputational risk to the Company
- Loss of key personnel without adequate succession (e.g., F&I Manager departure without replacement)
- Failure to provide required documentation within specified timeframes
- Material change in business model without notification and prior approval
- Failure to maintain required insurance coverage for more than 15 days
- Repeated EDD triggers without resolution

### 8.3 Off-boarding Process

Upon termination (automatic or discretionary):

1. **Immediate Actions (Day 0–1):**
   - Suspend all new transaction processing and/or loan funding
   - Notify the distributor in writing per agreement terms (immediate for automatic triggers; notice period per contract for discretionary)
   - Place account in read-only status in DMS
   - Initiate reserve fund reconciliation

2. **Short-term Actions (Day 2–30):**
   - Determine outstanding obligations: pending transactions, funded but not settled loans, open consumer applications
   - Initiate chargeback and fraud claims against reserve funds as applicable
   - Coordinate with Legal on contractual obligations, indemnification claims, and litigation hold if necessary
   - File SAR with FinCEN if suspicious activity was a factor in termination

3. **Wind-down Actions (Day 31–90):**
   - Release reserve funds after all claim periods have expired and no open claims remain
   - Provide final accounting to terminated distributor per agreement requirements
   - Archive all files per records retention policy (minimum 7 years)
   - Conduct post-mortem analysis to identify process improvements

4. **Consumer Protection:**
   - All consumers with open credit accounts originated through the terminated distributor must receive notification per applicable regulatory requirements
   - Servicing transitions do not affect consumer rights or contract terms

---

## 9. Governance & Review Cycle

### 9.1 Policy Ownership

| Role | Responsibility |
|------|---------------|
| **Chief Risk Officer** | Policy owner; ultimate accountability for policy effectiveness and compliance |
| **VP Credit Risk** | Day-to-day policy implementation; approval authority for High-risk exceptions; escalation point |
| **Director, Distributor Risk** | Operational ownership of onboarding procedures; approval for Medium-risk decisions |
| **Chief Compliance Officer** | Ensures regulatory compliance requirements are accurately reflected; co-approver on all policy revisions |
| **General Counsel** | Reviews and approves all contractual provisions; provides legal guidance on regulatory requirements |
| **Chief Information Security Officer** | Owns cybersecurity and data security requirements within this Policy |

### 9.2 Policy Review Frequency

- **Annual Review:** Full policy review by the Policy Owner and co-owners; any material changes submitted to the Risk Policy Committee for approval
- **Triggered Review:** Immediate review required upon:
  - Material regulatory change affecting covered activities (new CFPB rule, state law change, card network mandate)
  - Significant loss event attributable to a distributor relationship
  - Findings from Internal Audit or external examination
  - Board Risk Committee direction
- **Quarterly Policy Exception Review:** Risk Policy Committee reviews all active exceptions; expired exceptions must be renewed or closed

### 9.3 Change Management

- All proposed policy changes must be documented on the Policy Change Request Form (PCRF-001)
- Material changes (changes to approval authority, risk thresholds, prohibited categories) require Risk Policy Committee approval and Board Risk Committee notification
- Minor changes (clarifications, process updates, contact information) may be approved by the CRO with notification to the Risk Policy Committee
- All approved changes are effective on the date specified in the approval; retroactive changes require Board approval
- Policy version history is maintained by the Risk Policy Committee Secretary; all superseded versions are retained for 7 years

### 9.4 Training and Awareness

- All employees with distributor onboarding, underwriting, account management, or compliance responsibilities must complete annual training on this Policy
- Training completion is tracked in the Company's Learning Management System (LMS); non-compliance is reported to the relevant department head
- Policy summary is provided to all new hires in covered roles within 30 days of start date
- Material policy changes trigger mandatory supplemental training within 60 days of effective date

### 9.5 Reporting and Escalation

| Report | Frequency | Audience |
|--------|-----------|---------|
| Distributor Risk Dashboard | Monthly | CRO, VP Credit Risk, Director Distributor Risk |
| Portfolio Concentration Report | Monthly | Risk Policy Committee |
| Exception and Waiver Log | Quarterly | Risk Policy Committee; Board Risk Committee (summary) |
| Terminated Distributor Summary | Quarterly | CRO, Chief Compliance Officer |
| Policy Compliance Attestation | Annual | Board Risk Committee |
| Material Event Notification | Immediate (within 24 hours) | CRO, CCO, CEO, Board Risk Committee Chair |

---

*This Policy has been approved by the Risk Policy Committee and is effective as of the date stated on the cover page. Questions regarding interpretation or application of this Policy should be directed to the Chief Risk Officer.*

**Approved by:**

Chief Risk Officer: _________________________ Date: __________
Chief Compliance Officer: _________________________ Date: __________
General Counsel: _________________________ Date: __________
Board Risk Committee Chair: _________________________ Date: __________
