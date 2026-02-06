# Data Model Assumptions

This project is based on realistic telecom data modeling assumptions,
designed to mirror common industry practices.

---

## General Assumptions

- Data represents a **postpaid telecom business**
- All monetary values represent monthly recurring charges
- Usage data is aggregated at a **monthly level**
- Raw data is immutable and not modified after ingestion

---

## Customer & Subscription Assumptions

- A customer may have multiple subscriptions
- Each subscription belongs to a single plan at a given time
- Subscription status reflects the true lifecycle state

---

## Usage Assumptions

- Lower usage indicates declining engagement
- Usage may fluctuate month-to-month
- Missing usage values are treated as zero activity

---

## Billing & Payment Assumptions

- Payment gaps indicate billing stress
- Partial and late payments are valid churn signals
- Billing amounts are assumed to be accurate

---

## Customer Support Assumptions

- Not all churned customers raise complaints
- Complaint volume is an incomplete but important churn driver
- Resolution time impacts customer satisfaction

---

## Modeling Philosophy

- Simplicity and explainability are prioritized
- Business realism is preferred over synthetic perfection
- Machine learning supports analytics, not replaces it
