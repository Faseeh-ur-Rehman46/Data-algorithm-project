import os

# ---------------- App Settings ----------------

APP_NAME = "TextDetector"
DEBUG = True
HOST = "127.0.0.1"
PORT = 5000

# ---------------- Paths ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(BASE_DIR, "dataset", "chats")
MODEL_PATH = os.path.join(BASE_DIR, "model", "text_model.pkl")

# ---------------- ML Settings ----------------

RANDOM_STATE = 42
N_ESTIMATORS = 300

# ---------------- Detection Thresholds ----------------

REAL_THRESHOLD = 0.75
FAKE_THRESHOLD = 0.75

# ---------------- Security ----------------

MAX_TEXT_LENGTH = 1000

# ---------------- Logging ----------------

LOG_FILE = os.path.join(BASE_DIR, "logs", "app.log")