import re
from preprocess.decoder import decode_text

def normalize_text(text):

    # STEP 1 — decode MIME subject
    text = decode_text(text)

    # STEP 2 — normalize
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)

    return text
