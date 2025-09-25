# preprocessing.py
import pandas as pd
import numpy as np
from datetime import datetime


def basic_preprocess(df: pd.DataFrame) -> pd.DataFrame:
df = df.copy()
df['timestamp'] = pd.to_datetime(df['timestamp'])
# numeric transforms
df['amount_log'] = np.log1p(df['amount'])
# time features
df['hour'] = df['timestamp'].dt.hour
df['dayofweek'] = df['timestamp'].dt.dayofweek
# simple user-level aggregates (groupby)
agg = df.groupby('card_id').agg(
tx_count=('transaction_id','count'),
tx_mean_amt=('amount','mean'),
tx_std_amt=('amount','std')
).reset_index()
df = df.merge(agg, on='card_id', how='left')
df['tx_std_amt'] = df['tx_std_amt'].fillna(0.0)
# anomaly features
df['amount_to_mean'] = df['amount'] / (df['tx_mean_amt'] + 1e-6)
# fill na
df = df.fillna(0)
return df


if __name__ == '__main__':
import sys
path = sys.argv[1]
df = pd.read_csv(path)
df2 = basic_preprocess(df)
df2.to_csv('data_preprocessed.csv', index=False)
print('preprocessed -> data_preprocessed.csv')