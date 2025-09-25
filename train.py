# train.py
import argparse
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import lightgbm as lgb
import joblib
from preprocessing import basic_preprocess


FEATURE_COLS = [
'amount', 'amount_log', 'hour', 'dayofweek', 'tx_count', 'tx_mean_amt', 'tx_std_amt', 'amount_to_mean'
]


def train(data_path, model_out='model.joblib', scaler_out='scaler.joblib'):
df = pd.read_csv(data_path)
df = basic_preprocess(df)
X = df[FEATURE_COLS]
y = df['is_fraud']
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)


scaler = StandardScaler()
X_train[FEATURE_COLS] = scaler.fit_transform(X_train[FEATURE_COLS])
X_val[FEATURE_COLS] = scaler.transform(X_val[FEATURE_COLS])


train_data = lgb.Dataset(X_train, label=y_train)
val_data = lgb.Dataset(X_val, label=y_val)


params = {
'objective': 'binary',
'metric': 'auc',
'is_unbalance': True,
'learning_rate': 0.05,
'num_leaves': 31,
'seed': 42
}
model = lgb.train(params, train_data, valid_sets=[val_data], num_boost_round=1000, early_stopping_rounds=50)


joblib.dump(model, model_out)
joblib.dump(scaler, scaler_out)
print('Saved model ->', model_out)


if __name__ == '__main__':
parser = argparse.ArgumentParser()
parser.add_argument('--data', required=True)
parser.add_argument('--model-out', default='model.joblib')
parser.add_argument('--scaler-out', default='scaler.joblib')
args = parser.parse_args()
train(args.data, args.model_out, args.scaler_out)