import base64, hashlib, hmac, json, os, time
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from .database import get_db
from . import models as m

SECRET_KEY = os.getenv("COMPANY_SECRET_KEY", "CHANGE-THIS-SECRET-BEFORE-DEPLOYMENT")
bearer = HTTPBearer(auto_error=False)

def hash_password(password: str) -> str:
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 180000)
    return base64.b64encode(salt + digest).decode()

def verify_password(password: str, stored: str) -> bool:
    try:
        raw = base64.b64decode(stored.encode())
        salt, expected = raw[:16], raw[16:]
        actual = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 180000)
        return hmac.compare_digest(actual, expected)
    except Exception:
        return False

def issue_token(user):
    payload = {"sub": user.username, "role": user.role, "exp": int(time.time()) + 60*60*12}
    body = base64.urlsafe_b64encode(json.dumps(payload).encode()).decode().rstrip("=")
    sig = hmac.new(SECRET_KEY.encode(), body.encode(), hashlib.sha256).hexdigest()
    return body + "." + sig

def current_user(creds: HTTPAuthorizationCredentials = Depends(bearer), db: Session = Depends(get_db)):
    if not creds:
        raise HTTPException(401, "Sign in first")
    try:
        body, sig = creds.credentials.split(".", 1)
        expected = hmac.new(SECRET_KEY.encode(), body.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(sig, expected): raise ValueError()
        payload = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))
        if payload["exp"] < int(time.time()): raise ValueError()
        user = db.query(m.User).filter_by(username=payload["sub"], active=True).first()
        if not user: raise ValueError()
        return user
    except Exception:
        raise HTTPException(401, "Invalid or expired token")

def require_roles(*roles):
    def checker(user = Depends(current_user)):
        if user.role not in roles:
            raise HTTPException(403, "You do not have permission for this operation")
        return user
    return checker
