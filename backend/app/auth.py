"""Accounts and bearer-token sessions.

Passwords are stored as PBKDF2-HMAC-SHA256 hashes with a per-user salt, using
only the standard library. Tokens are random 32-byte strings kept in the
sessions table so a sign-out really revokes them.
"""

import hashlib
import hmac
import secrets
from datetime import datetime, timezone

from fastapi import Depends, Header, HTTPException

from . import db

PBKDF2_ROUNDS = 240_000


def hash_password(password, salt=None):
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), PBKDF2_ROUNDS)
    return f"pbkdf2_sha256${PBKDF2_ROUNDS}${salt}${digest.hex()}"


def verify_password(password, stored):
    try:
        _, rounds, salt, expected = stored.split("$")
    except ValueError:
        return False
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), int(rounds))
    return hmac.compare_digest(digest.hex(), expected)


def public_user(user):
    return {"id": user["id"], "name": user["name"], "email": user["email"]}


def start_session(user_id):
    token = secrets.token_urlsafe(32)
    db.create_session(user_id, token)
    return token


def register(name, email, password):
    name = (name or "").strip()
    email = (email or "").strip().lower()
    if len(name) < 2:
        raise HTTPException(400, "Please enter your name.")
    if "@" not in email or "." not in email.split("@")[-1]:
        raise HTTPException(400, "Please enter a valid email address.")
    if len(password or "") < 8:
        raise HTTPException(400, "Use a password with at least 8 characters.")
    if db.get_user_by_email(email):
        raise HTTPException(409, "An account with that email already exists. Sign in instead.")
    user_id = db.create_user(name, email, hash_password(password))
    user = db.get_user(user_id)
    return user, start_session(user_id)


def login(email, password):
    user = db.get_user_by_email((email or "").strip())
    if not user or not verify_password(password or "", user["password_hash"]):
        raise HTTPException(401, "Email or password is incorrect.")
    return public_user(user), start_session(user["id"])


def _expired(row):
    try:
        return datetime.fromisoformat(row["expires_at"]) < datetime.now(timezone.utc)
    except ValueError:
        return False


def user_from_token(token):
    if not token:
        return None
    session = db.get_session(token)
    if not session or _expired(session):
        if session:
            db.delete_session(token)
        return None
    user = db.get_user(session["user_id"])
    return public_user(user) if user else None


def optional_user(authorization: str | None = Header(None)):
    """Resolve the caller, but allow anonymous access when no token is sent."""
    if not authorization or not authorization.lower().startswith("bearer "):
        return None
    return user_from_token(authorization.split(" ", 1)[1].strip())


def current_user(authorization: str | None = Header(None)):
    user = optional_user(authorization)
    if not user:
        raise HTTPException(401, "Please sign in to continue.")
    return user


def require_owner(user_id, report):
    """404 rather than 403 so report ids of other users stay private."""
    if not report:
        raise HTTPException(404, "Report not found.")
    if report.get("user_id") not in (None, user_id):
        raise HTTPException(404, "Report not found.")
    return report


CurrentUser = Depends(current_user)
