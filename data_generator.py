import argparse
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random


CARD_TYPES = ['credit', 'debit']
CHANNELS = ['ecommerce', 'pos', 'atm', 'mobile']


def generate(n=100000, fraud_rate=0.002, start_date=None):
if start_date is None:
start_date = datetime.utcnow() - timedelta(days=30)
rows = []
for i in range(n):
ts = start_date + timedelta(seconds=random.randint(0, 30*24*3600))
amount = max(1.0, np.random.exponential(scale=80.0))
card_id = f"card_{random.randint(1, int(n/10))}"
user_id = f"user_{random.randint(1, int(n/20))}"
merchant_id = f"merch_{random.randint(1, 500)}"
channel = random.choice(CHANNELS)
card_type = random.choice(CARD_TYPES)
# simple heuristic for fraud: very large amounts + random chance
fraud = 1 if (random.random() < fraud_rate or (amount>2000 and random.random()<0.05)) else 0
rows.append({
'transaction_id': f"tx_{i}",
'timestamp': ts.isoformat(),
'amount': round(amount, 2),
'currency': 'USD',
'merchant_id': merchant_id,
'channel': channel,
'card_type': card_type,
'card_id': card_id,
'user_id': user_id,
'ip_address': f"203.0.113.{random.randint(1,254)}",
'is_fraud': fraud
})
df = pd.DataFrame(rows)
return df


if __name__ == '__main__':
parser = argparse.ArgumentParser()
parser.add_argument('--n', type=int, default=50000)
parser.add_argument('--out', type=str, default='data.csv')
args = parser.parse_args()
df = generate(n=args.n)
df.to_csv(args.out, index=False)
print(f"Wrote {len(df)} rows to {args.out}")