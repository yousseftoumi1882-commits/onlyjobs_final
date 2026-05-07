# Python: security.py

Generated from `backend/app/core/security.py`.

## Source

- Path: `backend/app/core/security.py`

## Imports

- `from datetime import datetime, timedelta`
- `from typing import Optional, Union`
- `from jose import JWTError, jwt`
- `from passlib.context import CryptContext`
- `from config import settings`

## Module Functions

- `verify_password(plain_password, hashed_password)`
- `get_password_hash(password)`
- `create_access_token(data, expires_delta)`
- `create_refresh_token(data)`
- `decode_token(token)`
