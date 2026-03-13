# B2B Onboarding Redesign

## Executive Summary

This document outlines the redesigned B2B onboarding process for distributor partners. The redesign integrates risk assessment, compliance checks, and operational setup into a streamlined, self-service-first experience while maintaining the rigour required by the Distributor Risk Policy.

---

## 1. Goals

- Reduce time-to-active from 30+ days to under 10 business days
- Embed risk scoring at each stage to replace the current end-of-process manual review
- Provide applicants with real-time status visibility
- Create a consistent, auditable record that feeds directly into the Distributor Risk Register

---

## 2. Current State Problems

| Problem | Impact |
|---|---|
| Risk review happens at the end, after significant onboarding effort | Wasted work when applications are rejected late |
| Paper/email-based document submission | Slow, error-prone, hard to audit |
| No status visibility for applicants | High support ticket volume |
| Siloed checks (legal, credit, compliance) run sequentially | Slow throughput |
| Risk tier not assigned until post-approval | Credit limits and terms set inconsistently |

---

## 3. Redesigned Process Overview

The new process runs in four stages. Automated risk signals are collected throughout, with human review triggered only when required by risk threshold or policy.

```
Stage 1: Expression of Interest & Pre-Qualification (Day 0–1)
    ↓
Stage 2: Due Diligence & Document Submission (Day 1–4)
    ↓
Stage 3: Risk Scoring & Approval Decision (Day 4–7)
    ↓
Stage 4: Activation & Operational Setup (Day 7–10)
```

---

## 4. Stage 1 — Expression of Interest & Pre-Qualification

### 4.1 Purpose
Filter out applicants who clearly do not meet baseline eligibility before any significant effort is invested by either party.

### 4.2 Applicant Actions
- Complete online Expression of Interest (EOI) form (estimated 10 minutes)
- Provide:
  - Legal company name and registration number
  - Country of incorporation and primary trading country
  - Business type (reseller, wholesaler, system integrator, etc.)
  - Estimated annual revenue and projected spend
  - Primary product categories of interest

### 4.3 Automated Pre-Qualification Checks
Run immediately on submission:

| Check | Source | Pass Criteria |
|---|---|---|
| Company registry validation | National registry APIs | Active, not dissolved |
| Sanctions screening (entity) | OFAC, UN, EU lists | No matches |
| Country risk classification | Internal country risk list | Not in Prohibited or High-Risk Restricted tier |
| Business type eligibility | Internal policy rules | Type is on approved distributor list |

### 4.4 Outcomes
- **Pass**: Applicant progresses to Stage 2. Automated email with portal invite sent within 1 hour.
- **Fail (hard)**: Application declined. Reason provided where legally permissible.
- **Refer**: Flagged for manual review before progressing (e.g. High-Risk Restricted country requires senior approval).

---

## 5. Stage 2 — Due Diligence & Document Submission

### 5.1 Purpose
Collect the documentation and data needed to complete KYB, credit, and compliance assessments in parallel.

### 5.2 Applicant Portal
A dedicated self-service portal (web-based, mobile-friendly) with:
- Checklist of required documents with inline guidance
- Upload capability with automatic format and quality checks
- Real-time progress bar
- Named contact and estimated timeline
- Status notifications via email and in-portal

### 5.3 Required Documents

**All Applicants**
- Certificate of Incorporation (or equivalent)
- Proof of registered address (dated within 3 months)
- Beneficial ownership declaration (UBO form) — individuals owning ≥ 25%
- Government-issued ID for each UBO
- Most recent 2 years of audited financial statements (or management accounts if < 3 years old)
- Signed Distributor Agreement (standard template provided; redlines require Legal review)
- Completed Anti-Bribery and Corruption (ABC) Policy declaration
- Trade references × 2

**Additional — Tier-Dependent**
| Applicant Profile | Additional Requirement |
|---|---|
| Credit limit requested > £500k | Latest 12-month bank statements |
| Operating in a High-Risk Restricted country | Enhanced Due Diligence (EDD) questionnaire |
| PEP connection identified | Source of funds declaration |
| Reseller of regulated products | Applicable licences/permits |

### 5.4 Parallel Review Tracks
Once documents are received, the following checks run simultaneously (not sequentially):

| Track | Owner | SLA |
|---|---|---|
| KYB & Sanctions (full entity + UBOs) | Compliance | 2 business days |
| Credit assessment | Finance | 2 business days |
| Contract review | Legal | 2 business days (standard); 5 days (redlined) |
| References | Commercial | 2 business days |

---

## 6. Stage 3 — Risk Scoring & Approval Decision

### 6.1 Risk Score Calculation
The risk score is generated automatically from inputs collected in Stages 1 and 2. Scores feed directly into the Distributor Risk Register.

**Score Components**

| Category | Weight | Inputs |
|---|---|---|
| Country Risk | 25% | Registered country, primary trading country |
| Financial Stability | 25% | Revenue trend, debt/equity ratio, credit bureau score |
| Compliance & Integrity | 30% | Sanctions result, PEP status, ABC declaration, adverse media |
| Business Relationship | 20% | Trade references, years trading, business type |

**Risk Tier Assignment**

| Composite Score | Risk Tier | Review Required |
|---|---|---|
| 80–100 | Low | Automated approval eligible |
| 60–79 | Medium | Commercial Manager sign-off |
| 40–59 | High | Head of Compliance + Finance Director sign-off |
| < 40 | Critical | Decline (or Group CISO escalation) |

### 6.2 Approval Workflow

```
Risk Score Generated
       │
       ├─ Low Tier ──────────────────► Auto-Approved (same day)
       │
       ├─ Medium Tier ───────────────► Commercial Manager review (1 business day SLA)
       │
       ├─ High Tier ─────────────────► Compliance + Finance review (2 business days SLA)
       │
       └─ Critical ──────────────────► Declined / Escalated
```

All approval decisions are logged with timestamp, approver identity, and rationale. Decisions are immutable once recorded.

### 6.3 Conditional Approvals
Where an application is approved subject to conditions (e.g. reduced credit limit, enhanced monitoring), conditions are:
- Documented in the Risk Register
- Communicated to the distributor in writing
- Reviewed at the next scheduled risk review date

### 6.4 Declines
- Declined applicants receive written notification within 1 business day of decision
- Reason provided where legally permissible
- 6-month cooling-off period before reapplication, unless circumstances have materially changed

---

## 7. Stage 4 — Activation & Operational Setup

### 7.1 Purpose
Configure the distributor in all relevant systems and enable trading.

### 7.2 Activation Checklist

| Task | Owner | Automated? |
|---|---|---|
| Create distributor record in ERP | Finance Ops | Yes (via API on approval) |
| Assign credit limit | Finance | Yes (from approved risk tier) |
| Configure pricing tier | Commercial | Manual (1 hour) |
| Set up portal/EDI access | IT | Yes (automated provisioning) |
| Allocate account manager | Commercial | Manual |
| Issue welcome pack and trading guidelines | Commercial | Yes (templated email) |
| Schedule 30-day check-in | Account Manager | Manual |
| Add to Distributor Risk Register | Compliance | Yes (auto-populated from Stage 3 score) |

### 7.3 Welcome Pack Contents
- Approved credit limit and payment terms
- Pricing schedule and discount structure
- Portal access credentials and user guide
- Key contacts directory
- Escalation and dispute resolution procedure
- Next risk review date

### 7.4 Day-1 Trading Requirements
The distributor may not place orders until:
- [ ] ERP record is active
- [ ] Signed Distributor Agreement is received (wet or e-signature)
- [ ] Credit limit is set
- [ ] Portal access is confirmed

---

## 8. Risk Register Integration

Every approved distributor is automatically added to the Distributor Risk Register with the following fields populated at onboarding:

| Field | Source |
|---|---|
| Distributor ID | ERP system (auto-assigned) |
| Legal Entity Name | Stage 1 EOI |
| Country | Stage 1 EOI |
| Risk Tier | Stage 3 scoring |
| Composite Risk Score | Stage 3 scoring |
| Approval Date | Stage 3 workflow |
| Approver(s) | Stage 3 workflow |
| Credit Limit | Stage 4 setup |
| Next Review Date | Calculated: approval date + review cycle per tier |
| Conditions / Flags | Stage 3 conditional approval notes |

Risk register entries are read-only for onboarding data. Updates post-onboarding follow the Distributor Risk Register maintenance process.

---

## 9. Ongoing Monitoring Triggers

Onboarding is the start of the risk relationship, not the end. The following events trigger an out-of-cycle risk review:

- Adverse media hit on distributor or UBO
- Sanctions list addition (screened daily)
- Missed payment or credit limit breach
- Material change in ownership or UBOs
- Change of primary trading country
- Customer complaint alleging distributor misconduct
- Distributor requests credit limit increase > 20%

---

## 10. Roles & Responsibilities

| Role | Stage 1 | Stage 2 | Stage 3 | Stage 4 |
|---|---|---|---|---|
| Compliance | Sanctions check | KYB, EDD | Risk score, approval (High+) | Risk Register |
| Finance | — | Credit assessment | Credit limit (High+) | ERP setup, credit limit |
| Legal | — | Contract review | — | — |
| Commercial / Account Manager | — | References | Approval (Medium) | Pricing, welcome pack |
| IT / Finance Ops | — | Portal access | — | System provisioning |

---

## 11. Key Metrics & SLAs

| Metric | Target |
|---|---|
| Time from EOI to activation (Low risk) | ≤ 7 business days |
| Time from EOI to activation (Medium risk) | ≤ 10 business days |
| Time from EOI to activation (High risk) | ≤ 15 business days |
| Pre-qualification response time | ≤ 1 business hour |
| Document review completion (all parallel tracks) | ≤ 2 business days |
| Approval decision (Medium tier) | ≤ 1 business day post review |
| Approval decision (High tier) | ≤ 2 business days post review |
| Activation task completion post-approval | ≤ 1 business day |
| Distributor portal uptime | ≥ 99.5% |

---

## 12. Technology Requirements

| Capability | Requirement |
|---|---|
| EOI & document portal | Web-based, mobile-responsive, secure upload (AES-256), audit log |
| Sanctions screening | API integration to OFAC, UN, EU, HMT lists; daily refresh |
| Company registry lookup | API to Companies House (UK) and equivalent per country |
| Risk scoring engine | Configurable weighting; full audit trail; version-controlled rules |
| Approval workflow | Role-based; SLA tracking; escalation on breach; immutable decision log |
| ERP integration | REST API; auto-create distributor record on approval event |
| Risk Register | Auto-populated on approval; linked to ongoing monitoring |
| Notifications | Email + in-portal; configurable triggers |

---

## 13. Implementation Roadmap

### Phase 1 — Quick Wins (Weeks 1–4)
- Standardise document checklist and upload to shared portal (SharePoint/Google Drive interim)
- Parallelise Stage 2 review tracks (process change, no tech required)
- Implement automated pre-qualification sanctions check (API)
- Create Risk Register template aligned to Stage 3 scoring

### Phase 2 — Core Platform (Weeks 5–12)
- Build distributor self-service portal (EOI form, document upload, status tracker)
- Implement automated risk scoring engine
- Build approval workflow with role-based access and SLA tracking
- ERP integration for auto-provisioning

### Phase 3 — Optimisation (Weeks 13–20)
- Add ongoing monitoring integrations (daily sanctions refresh, adverse media)
- Dashboard for Commercial and Compliance teams
- Reporting and audit exports
- Distributor portal enhancements (order status, statements)

---

## 14. Change Management

- All current onboarding staff to complete 2-hour process walkthrough before Phase 1 go-live
- Updated RACI and role descriptions published before each phase
- 30-day parallel run (old and new process) during Phase 2 transition
- Distributor-facing comms sent 30 days before new portal launch

---

## 15. Document Control

| Field | Detail |
|---|---|
| Document Title | B2B Onboarding Redesign |
| Version | 1.0 |
| Status | Draft for Review |
| Owner | Head of Commercial Operations |
| Reviewers | Compliance, Finance, Legal, IT |
| Date | 2026-03-13 |
| Next Review | 2026-09-13 |
