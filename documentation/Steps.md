# Steps Done in This Project (Simple Version)

This file describes the steps I followed to complete this project.
It is written for my own understanding and future reference.

---

## Step 1: File Structure Creation
I created a proper folder structure for the project to keep things organized.
Folders were created for analytics notebooks, raw data, processed data,
dashboards, scripts, and documentation.

---

## Step 2: Data Generation (with noise)
I generated dummy telecom data using Python libraries such as:
- pandas
- numpy
- faker

The data includes:
- Customers
- Subscriptions
- Monthly usage
- Billing and payments
- Customer support tickets

Noise was intentionally added (missing values, inconsistent categories)
to make the data closer to real-world telecom data.

---

## Step 3: Upload Project to Google Drive
I uploaded the entire project folder to Google Drive
because I wanted to perform data analysis using Google Colab.

This made it easier to:
- Access files from anywhere
- Use Colab notebooks without local setup issues

---

## Step 4: Data Analysis in Google Colab
I mounted Google Drive in Colab and imported the CSV files.
Then I performed data analysis using Jupyter notebooks.

This included:
- Data quality checks
- Cleaning and standardizing data
- Creating processed analytics tables

---

## Step 5: Churn Driver Analysis
I analyzed the processed data to understand why customers churn.

This analysis focused on:
- Usage behavior (voice, data, SMS)
- Billing and payment gaps
- Customer support tickets
- Plan-level and region-level patterns

No machine learning was used in this step.

---

## Step 6: Churn Risk Scoring
I used a simple and explainable machine learning model
(Logistic Regression) to calculate churn risk scores.

The goal was:
- To rank customers by churn risk
- Not to build a complex or black-box model

Risk buckets (Low, Medium, High) were created for easier interpretation.

---

## Step 7: Retention Insights
I converted churn risk scores into business insights by:
- Calculating expected revenue at risk
- Identifying high-risk, high-value subscriptions
- Defining basic retention actions for each risk group

---

## Step 8: Power BI Dashboards
I built a single Power BI report with three pages:
1. Executive Overview
2. Retention Prioritization
3. Churn Driver Insights

These dashboards help visualize:
- Churn trends
- Revenue at risk
- High-risk customers
- Key churn drivers

---

## Step 9: Documentation and GitHub Upload
I added documentation files to explain:
- Business problem
- Churn definition
- Data assumptions
- Success metrics
- Project steps

Finally, I uploaded the complete project to GitHub
so it can be shared and viewed by others.
