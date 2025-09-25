# serve.py
except Exception:
explainer = None


fs = SimpleFeatureStore()


FEATURE_COLS = [
'amount', 'amount_log', 'hour', 'dayofweek', 'tx_count', 'tx_mean_amt', 'tx_std_amt', 'amount_to_mean'
]


class Tx(BaseModel):
transaction_id: str
timestamp: str
amount: float
currency: str
merchant_id: str
channel: str
card_type: str
card_id: str
user_id: str
ip_address: str


@app.post('/score')
def score(tx: Tx):
rec = tx.dict()
df = pd.DataFrame([rec])
df = basic_preprocess(df)
# enrich with feature store (if any)
fs_key = f"card_{rec['card_id']}"
feats = fs.get_features(fs_key)
for k,v in feats.items():
if k in df.columns:
df.loc[0, k] = v
X = df[FEATURE_COLS]
X_scaled = scaler.transform(X)
prob = float(model.predict_proba(X_scaled)[:,1][0])


decision = 'ALLOW'
if prob > 0.8:
decision = 'BLOCK'
elif prob > 0.5:
decision = 'REVIEW'


explanations = []
if explainer is not None:
shap_vals = explainer.shap_values(X)
# pick top 3 features by absolute shap
idx = np.argsort(-np.abs(shap_vals).mean(axis=0))[:3]
explanations = [FEATURE_COLS[i] for i in idx]


# save features back to feature store: simplistic update
fs.set_features(fs_key, {
'tx_count': float(df.loc[0, 'tx_count']),
'tx_mean_amt': float(df.loc[0, 'tx_mean_amt'])
})


return {
'transaction_id': rec['transaction_id'],
'fraud_prob': prob,
'decision': decision,
'model_version': 'v1',
'explanations': explanations
}