"""
auth_service.py
----------------
Handles basic authentication, token issuance and password hashing.
"""

import hashlib
import hmac
import base64
import json
import time
from typing import Dict, Optional
from config import Config

cfg = Config()


class AuthService:
    """Lightweight JWT-like token service."""

    def _init_(self, secret_key: Optional[str] = None):
        self.secret_key = (secret_key or cfg.SECRET_KEY).encode()

    def hash_password(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    def verify_password(self, plain: str, hashed: str) -> bool:
        return self.hash_password(plain) == hashed

    def _sign(self, data: str) -> str:
        return base64.urlsafe_b64encode(
            hmac.new(self.secret_key, data.encode(), hashlib.sha256).digest()
        ).decode()

    def create_token(self, payload: Dict[str, str], exp: int = 3600) -> str:
        payload["exp"] = int(time.time()) + exp
        data = json.dumps(payload)
        signature = self._sign(data)
        token = base64.urlsafe_b64encode(data.encode()).decode() + "." + signature
        return token

    def verify_token(self, token: str) -> Optional[Dict[str, str]]:
        try:
            data_b64, signature = token.split(".")
            data = base64.urlsafe_b64decode(data_b64.encode()).decode()
            expected_sig = self._sign(data)
            if not hmac.compare_digest(expected_sig, signature):
                return None
            payload = json.loads(data)
            if time.time() > payload["exp"]:
                return None
            return payload
        except Exception:
            return None