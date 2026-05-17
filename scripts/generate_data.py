import pandas as pd
import random
from faker import Faker
import uuid
from datetime import datetime, timedelta
import os

# Initialize Faker with Spanish (Colombia) locale
fake = Faker(['es_CO'])

# Configuration
NUM_USERS = 100
NUM_ACCOUNTS = 150  # Some users will have more than one account
NUM_TRANSACTIONS = 2000
COLOMBIAN_CITIES = ['Barranquilla', 'Bogotá', 'Medellín', 'Cali', 'Cartagena', 'Pereira', 'Bucaramanga']

# --- 1. GENERATE USERS TABLE ---
users = []
for _ in range(NUM_USERS):
    users.append({
        "user_id": str(uuid.uuid4())[:8], # Simplified UUID
        "full_name": fake.name(),
        "city_residence": random.choice(COLOMBIAN_CITIES),
        "risk_score": round(random.uniform(0, 1), 2),
        "created_at": fake.date_time_between(start_date='-2y', end_date='-1y')
    })

df_users = pd.DataFrame(users)

# --- 2. GENERATE ACCOUNTS TABLE ---
accounts = []
account_types = ['Savings', 'Credit']
statuses = ['Active', 'Active', 'Active', 'Frozen', 'Flagged'] # Weighted towards 'Active'

for i in range(NUM_ACCOUNTS):
    user = df_users.sample(1).iloc[0]
    accounts.append({
        "account_id": 1000 + i,
        "user_id": user['user_id'],
        "account_type": random.choice(account_types),
        "balance": round(random.uniform(50000, 10000000), 2),
        "status": random.choice(statuses)
    })

df_accounts = pd.DataFrame(accounts)

# --- 3. GENERATE TRANSACTIONS TABLE ---
transactions = []
trans_types = ['Transfer', 'Withdrawal', 'POS Purchase']
categories = ['Groceries', 'Gambling', 'Electronics', 'Restaurants', 'Travel', 'Crypto Exchange']
device_ids = [f"DEV-{random.randint(10000, 99999)}" for _ in range(NUM_USERS)]

for i in range(NUM_TRANSACTIONS):
    account = df_accounts.sample(1).iloc[0]
    
    # We match device_id to the user of the account for consistency
    # (Though a fraudster might use a different device, which is a good insight!)
    user_index = df_users[df_users['user_id'] == account['user_id']].index[0]
    
    # Logic for "Suspicious" data: 5% of transactions will be far from home
    if random.random() < 0.05:
        location = random.choice([c for c in COLOMBIAN_CITIES if c != account.name])
    else:
        # We find the city where the user lives to keep it realistic
        location = df_users.iloc[user_index]['city_residence']

    transactions.append({
        "transaction_id": 50000 + i,
        "account_id": account['account_id'],
        "amount": round(random.uniform(2000, 5000000), 2),
        "transaction_type": random.choice(trans_types),
        "merchant_category": random.choice(categories),
        "location_city": location,
        "device_id": random.choice(device_ids),
        "created_at": fake.date_time_between(start_date='-6m', end_date='now')
    })

df_transactions = pd.DataFrame(transactions)

# --- CREATE DIRECTORY ---
output_dir = 'raw_data'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)
    print(f"📁 Created directory: {output_dir}")

# --- SAVE TO CSV ---
# We use os.path.join to ensure the path works on both Windows and Mac/Linux
df_users.to_csv(os.path.join(output_dir, 'users.csv'), index=False)
df_accounts.to_csv(os.path.join(output_dir, 'accounts.csv'), index=False)
df_transactions.to_csv(os.path.join(output_dir, 'transactions.csv'), index=False)

print(f"✅ Success! Generated 3 CSV files in the '{output_dir}' folder.")
print(f"Stats: {NUM_USERS} Users, {NUM_ACCOUNTS} Accounts, {NUM_TRANSACTIONS} Transactions.")