# extract_features.py
import numpy as np
from lcs import lcs_ratio

def extract_features(messages, prev_messages=None):
    """
    Converts list of messages to numerical features:
    - Message length
    - Word count
    - LCS similarity with previous messages (if provided)
    """
    features = []
    prev_messages = prev_messages or []
    for msg in messages:
        length = len(msg)
        words = len(msg.split())
        lcs_score = 0
        if prev_messages:
            lcs_vals = [lcs_ratio(msg, prev) for prev in prev_messages]
            lcs_score = np.mean(lcs_vals) if lcs_vals else 0
        features.append([length, words, lcs_score])
        prev_messages.append(msg)
    return np.array(features)