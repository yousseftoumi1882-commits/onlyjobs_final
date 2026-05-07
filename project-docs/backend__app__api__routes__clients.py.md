# Python: clients.py

Generated from `backend/app/api/routes/clients.py`.

## Source

- Path: `backend/app/api/routes/clients.py`

## Imports

- `from fastapi import APIRouter, Depends, HTTPException, status`
- `from sqlalchemy.orm import Session`
- `from typing import List`
- `from app.core.database import get_db`
- `from app.core.security import get_password_hash`
- `from app.models.client import Client`
- `from app.schemas.client import ClientCreate, ClientUpdate, ClientResponse`

## Module Functions

- `get_all_clients(skip, limit, db)`
- `get_client(client_id, db)`
- `update_client(client_id, client_update, db)`
- `delete_client(client_id, db)`
