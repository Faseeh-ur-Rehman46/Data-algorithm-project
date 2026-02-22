import joblib
from chat_parser import parse_plain_messages
from style_similarity import lcs_similarity

# Load trained model
model = joblib.load("model/text_model.pkl")

# Load only YOUR style messages
prev_messages = parse_plain_messages("dataset/chats/my_chat.txt")

def predict_message(msg):
    """
    Returns (label, suspicious_score)
    - Only YOUR style messages are REAL
    - Incoming messages are NOT added to history
    - Dynamic scoring using LCS similarity
    """
    if msg in prev_messages:
        return "REAL", 0.0

    similarities = [lcs_similarity(msg, m) for m in prev_messages]
    max_sim = max(similarities) if similarities else 0
    suspicious_score = round((1 - max_sim) * 100, 2)

    label = "REAL" if suspicious_score < 30 else "SUSPICIOUS"

    return label, suspicious_score