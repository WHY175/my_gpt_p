import base64, hashlib, hmac, json, time
from src.core.config import settings
def _enc(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("utf-8")
def _dec(data: str) -> bytes:
    return base64.urlsafe_b64decode(data + "=" * ((4 - len(data) % 4) % 4))
def create_token(payload: dict) -> str:
    header = {"alg": "HS256", "typ": "JWT"}
    payload = payload.copy()
    payload["exp"] = int(time.time()) + settings.JWT_EXPIRE_SECONDS
    h = _enc(json.dumps(header, separators=(",", ":")).encode())
    p = _enc(json.dumps(payload, separators=(",", ":")).encode())
    sig = hmac.new(settings.JWT_SECRET.encode(), f"{h}.{p}".encode(), hashlib.sha256).digest()
    return f"{h}.{p}.{_enc(sig)}"
def verify_token(token: str):
    try:
        h, p, s = token.split(".")
        sig = hmac.new(settings.JWT_SECRET.encode(), f"{h}.{p}".encode(), hashlib.sha256).digest()
        if not hmac.compare_digest(_enc(sig), s):
            return None
        payload = json.loads(_dec(p))
        if int(payload.get("exp", 0)) < int(time.time()):
            return None
        return payload
    except Exception:
        return None
