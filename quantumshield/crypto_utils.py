"""Phase 4: turn the verified BB84 key into an AES-256-GCM key and encrypt."""
import hashlib, os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag


def derive_key(bits):
    return hashlib.sha256("".join(map(str, bits)).encode()).digest()   # 32 bytes


def encrypt(bits, message):
    nonce = os.urandom(12)
    ct = AESGCM(derive_key(bits)).encrypt(nonce, message.encode(), None)
    return (nonce + ct).hex()


def decrypt(bits, token):
    raw = bytes.fromhex(token)
    try:
        return AESGCM(derive_key(bits)).decrypt(raw[:12], raw[12:], None).decode()
    except InvalidTag:
        return None
