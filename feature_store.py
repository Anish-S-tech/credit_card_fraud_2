# feature_store.py
import os
try:
import redis
except Exception:
redis = None


class SimpleFeatureStore:
"""If Redis available, will use it; else uses in-memory dict."""
def __init__(self):
self.client = None
if redis is not None and os.getenv('USE_REDIS','0') == '1':
self.client = redis.Redis.from_url(os.getenv('REDIS_URL','redis://localhost:6379'))
else:
self._store = {}


def set_features(self, key: str, features: dict):
if self.client:
self.client.hmset(key, {k: str(v) for k,v in features.items()})
else:
self._store[key] = features


def get_features(self, key: str) -> dict:
if self.client:
raw = self.client.hgetall(key)
return {k.decode(): float(v.decode()) for k,v in raw.items()} if raw else {}
else:
return self._store.get(key, {})


# example usage
if __name__ == '__main__':
fs = SimpleFeatureStore()
fs.set_features('card_card_1', {'tx_count': 10, 'tx_mean_amt': 70.2})
print(fs.get_features('card_card_1'))