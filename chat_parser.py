# chat_parser.py
def parse_plain_messages(file_path):
    """
    Reads a plain text file where each line is one message.
    Returns a list of messages.
    """
    messages = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                messages.append(line)
    return messages