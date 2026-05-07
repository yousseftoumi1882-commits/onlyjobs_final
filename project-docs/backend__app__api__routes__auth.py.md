# Python: auth.py

Generated from `backend/app/api/routes/auth.py`.

## Source

- Path: `backend/app/api/routes/auth.py`

## Imports

- `from fastapi import APIRouter, Depends, HTTPException, status`
- `from sqlalchemy.orm import Session`
- `from app.core.database import get_db`
- `from app.core.security import verify_password, get_password_hash, create_access_token`
- `from app.models.client import Client`
- `from app.schemas.client import ClientCreate, ClientResponse, ClientLogin`
- `from app.schemas.auth import Token, LoginRequest`

## Module Functions

- `register_client(client, db)`
- `login(login_data, db)`
- `get_current_user(token, db)`
