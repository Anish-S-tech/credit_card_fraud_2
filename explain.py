# explain.py
import joblib
import shap
import numpy as np
import pandas as pd
from train import FEATURE_COLS


model = joblib.load('model.joblib')
# load a sample of training data to init explainer - if none, use random
try:
sample = pd.read_csv('data.csv').sample(1000)[FEATURE_COLS]
except Exception:
sample = pd.DataFrame(np.random.randn(100, len(FEATURE_COLS)), columns=FEATURE_COLS)


explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(sample)
joblib.dump(explainer, 'shap_explainer.joblib')
print('Saved shap_explainer.joblib')