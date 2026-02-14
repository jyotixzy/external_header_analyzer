# def decode_text(text):
#     return text
# from email.header import decode_header

# def decode_text(encoded_text):

#     decoded_parts = decode_header(encoded_text)
#     decoded_string = ""

#     for part, encoding in decoded_parts:

#         if isinstance(part, bytes):
#             decoded_string += part.decode(encoding or "utf-8", errors="ignore")
#         else:
#             decoded_string += part

#     return decoded_string
# decoder.py
from email.header import decode_header
from urllib.parse import unquote  # <<< important

def decode_text(encoded_text):
    # Step 1 — decode RFC 2047 MIME header
    decoded_parts = decode_header(encoded_text)
    decoded_string = ""
    for part, encoding in decoded_parts:
        if isinstance(part, bytes):
            decoded_string += part.decode(encoding or "utf-8", errors="ignore")
        else:
            decoded_string += part

    # Step 2 — decode URL-encoded characters like %20
    decoded_string = unquote(decoded_string)

    return decoded_string
