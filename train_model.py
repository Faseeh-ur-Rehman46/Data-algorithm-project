import os
import random
import joblib
from chat_parser import parse_plain_messages
from extract_features import extract_features
from sklearn.ensemble import RandomForestClassifier

# ------------------------
# Load YOUR style messages
# ------------------------
dataset_path = "dataset/chats/my_chat.txt"

if not os.path.exists(dataset_path):
    raise FileNotFoundError(f"{dataset_path} not found! Add your chat file here.")

messages = parse_plain_messages(dataset_path)
if not messages:
    raise ValueError("No messages found! Make sure each line in my_chat.txt is one message.")

# ------------------------
# Generate realistic SUSPICIOUS messages
# ------------------------
def generate_suspicious(messages, n=None):
    suspicious = []
    n = n or len(messages)
    random_words = ["please", "today", "meeting", "go", "class", "task", "help", "ok", "later"]

    for _ in range(n):
        msg = random.choice(messages)
        words = msg.split()

        # Shuffle 20-50% words
        if len(words) > 1:
            idx_to_shuffle = random.sample(range(len(words)), max(1, len(words)//3))
            words_to_shuffle = [words[i] for i in idx_to_shuffle]
            random.shuffle(words_to_shuffle)
            for idx, i in enumerate(idx_to_shuffle):
                words[i] = words_to_shuffle[idx]

        # Replace 10-20% of words with random words
        for i in range(len(words)):
            if random.random() < 0.2:
                words[i] = random.choice(random_words)

        # Truncate or extend
        if random.random() < 0.2:
            if len(words) > 3:
                words = words[:-1]
            else:
                words.append(random.choice(random_words))

        suspicious.append(" ".join(words))
    return suspicious

suspicious_msgs = generate_suspicious(messages, n=len(messages))

# ------------------------
# Combine REAL + SUSPICIOUS
# ------------------------
all_msgs = messages + suspicious_msgs
labels = ["REAL"]*len(messages) + ["SUSPICIOUS"]*len(suspicious_msgs)

# ------------------------
# Extract features
# ------------------------
X = extract_features(all_msgs)

# ------------------------
# Train RandomForest
# ------------------------
model = RandomForestClassifier(n_estimators=150, random_state=42)
model.fit(X, labels)

# ------------------------
# Save model
# ------------------------
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/text_model.pkl")

print(f"Model trained: {len(messages)} REAL + {len(suspicious_msgs)} SUSPICIOUS messages")