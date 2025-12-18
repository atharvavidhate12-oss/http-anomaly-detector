import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from sklearn.ensemble import IsolationForest
from utils.log_parser import parse_logs
from ml.feature_extractor import extract_features
import pickle

LOG_FILE = Path(__file__).parent.parent / "logs" / "access.log"
MODEL_FILE = Path(__file__).parent / "anomaly_model.pkl"

logs = parse_logs(str(LOG_FILE))
X = extract_features(logs)

model = IsolationForest(
    n_estimators=100,
    contamination=0.1,
    random_state=42
)

model.fit(X)

with open(MODEL_FILE, "wb") as f:
    pickle.dump(model, f)

print("[+] ML model trained and saved")
