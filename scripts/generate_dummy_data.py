print("🚀 Script started")





import os
import glob

for f in glob.glob("data/raw/*.csv"):
    os.remove(f)




# -----------------------------
# IMPORTS
# -----------------------------
from faker import Faker
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


fake = Faker("en_IN")

os.makedirs("data/raw", exist_ok=True)

np.random.seed(42)
random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------
NUM_CUSTOMERS = 400
NUM_SUBSCRIPTIONS = 600
MONTHS = pd.date_range("2024-01-01", "2024-12-01", freq="MS")

CITY_REGION_MAP = {
    "Mumbai": "West",
    "Pune": "West",
    "Delhi": "North",
    "Bangalore": "South",
    "Hyderabad": "South"
}

PLANS = {
    "Basic 399": 399,
    "Standard 599": 599,
    "Premium 999": 999
}

ISSUE_CATEGORIES = ["Network", "Billing", "Service", "Activation"]

# -----------------------------
# CUSTOMERS
# -----------------------------
customers = []

for i in range(NUM_CUSTOMERS):
    profile = fake.simple_profile()

    city = random.choice(list(CITY_REGION_MAP.keys()))

    customers.append({
        "customer_id": f"CUST{i+1}",
        "first_name": None if random.random() < 0.1 else profile["name"].split(" ")[0],
        "last_name": None if random.random() < 0.1 else profile["name"].split(" ")[-1],
        "gender": random.choice(["M", "F", None]),
        "age": None if random.random() < 0.15 else random.randint(18, 65),
        "city": city,
        "region": CITY_REGION_MAP[city],
        "created_date": fake.date_between(start_date="-5y", end_date="-1y")
    })

customers_df = pd.DataFrame(customers)

# -----------------------------
# SUBSCRIPTIONS
# -----------------------------
subscriptions = []
churned_ids = set(random.sample(range(NUM_SUBSCRIPTIONS), int(NUM_SUBSCRIPTIONS * 0.06)))

for i in range(NUM_SUBSCRIPTIONS):
    customer_id = random.choice(customers_df["customer_id"])
    plan_name = random.choice(list(PLANS.keys()))

    start_date = datetime(2022, 1, 1) + timedelta(days=random.randint(0, 600))
    churned = i in churned_ids

    end_date = (
        start_date + timedelta(days=random.randint(180, 500))
        if churned else None
    )

    subscriptions.append({
        "subscription_id": f"SUB{i+1}",
        "customer_id": customer_id,
        "phone_number": fake.msisdn()[:10],
        "plan_name": plan_name,
        "plan_type": "Postpaid",
        "monthly_fee": PLANS[plan_name],
        "start_date": start_date,
        "end_date": end_date if random.random() > 0.1 else None,
        "status": random.choice(["Active", "ACTIVE", "active"]) if not churned else "Cancelled"
    })

subscriptions_df = pd.DataFrame(subscriptions)

# -----------------------------
# USAGE MONTHLY
# -----------------------------
usage = []

for _, sub in subscriptions_df.iterrows():
    for idx, month in enumerate(MONTHS):

        if sub["end_date"] and month > sub["end_date"] + timedelta(days=60):
            continue

        # Gradual usage decline before churn
        decline_factor = 1
        if sub["status"] == "Cancelled" and idx > 6:
            decline_factor = random.uniform(0.3, 0.6)

        data_usage = max(0, random.gauss(15, 5) * decline_factor)

        usage.append({
            "usage_month_id": f"U{sub.subscription_id}{month.strftime('%Y%m')}",
            "subscription_id": sub.subscription_id,
            "usage_month": month,
            "voice_minutes": max(0, int(random.gauss(300, 100) * decline_factor)),
            "data_gb": round(data_usage, 2),
            "sms_count": max(0, int(random.gauss(50, 20)))
        })

usage_df = pd.DataFrame(usage)

# -----------------------------
# BILLING PAYMENTS
# -----------------------------
billing = []

for _, sub in subscriptions_df.iterrows():
    for month in MONTHS:
        payment_status = random.choices(
            ["Paid", "Late", "Unpaid"],
            weights=[0.78, 0.15, 0.07]
        )[0]

        paid_amount = (
            sub.monthly_fee if payment_status == "Paid"
            else sub.monthly_fee * random.uniform(0.5, 0.9)
            if payment_status == "Late"
            else 0
        )

        billing.append({
            "bill_id": f"B{sub.subscription_id}{month.strftime('%Y%m')}",
            "subscription_id": sub.subscription_id,
            "billing_month": month,
            "billed_amount": sub.monthly_fee,
            "paid_amount": round(paid_amount, 2),
            "payment_status": payment_status,
            "payment_date": None if payment_status != "Paid"
            else month + timedelta(days=random.randint(1, 15))
        })

billing_df = pd.DataFrame(billing)

# -----------------------------
# CUSTOMER SUPPORT
# -----------------------------
tickets = []

for _, sub in subscriptions_df.iterrows():
    if random.random() < 0.25:
        for _ in range(random.randint(1, 3)):
            resolved = random.random() > 0.25
            tickets.append({
                "ticket_id": f"T{sub.subscription_id}{random.randint(100,999)}",
                "subscription_id": sub.subscription_id,
                "ticket_date": random.choice(MONTHS),
                "issue_category": random.choice(ISSUE_CATEGORIES),
                "resolution_status": "Resolved" if resolved else "Open",
                "resolution_days": random.randint(1, 10) if resolved else None
            })

support_df = pd.DataFrame(tickets)

# -----------------------------
# SAVE FILES
# -----------------------------
customers_df.to_csv("data/raw/customers.csv", index=False)
subscriptions_df.to_csv("data/raw/subscriptions.csv", index=False)
usage_df.to_csv("data/raw/usage_monthly.csv", index=False)
billing_df.to_csv("data/raw/billing_payments.csv", index=False)
support_df.to_csv("data/raw/customer_support.csv", index=False)

print("✅ Telecom dummy data generated successfully!")
