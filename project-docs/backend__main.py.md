# Python: main.py

Generated from `backend/main.py`.

## Source

- Path: `backend/main.py`

## Imports

- `from fastapi import FastAPI, Depends, HTTPException, UploadFile, File`
- `from fastapi.middleware.cors import CORSMiddleware`
- `from fastapi.staticfiles import StaticFiles`
- `from database import get_session`
- `from sqlmodel import Session, select, func`
- `from models import Utilisateur, Freelancer, Admin, Client, Profil, Annonce, Rating, Report, Service`
- `from pydantic import BaseModel`
- `from typing import Optional`
- `from datetime import datetime`
- `os`
- `uuid`

## Module Functions

- `login(credentials, session)`
- `register(data, session)`
- `create_user(user, session)`
- `read_users(session)`
- `read_user(user_id, session)`
- `delete_user(user_id, session)`
- `create_freelancer(freelancer, session)`
- `read_freelancers(session)`
- `read_freelancer(freelancer_id, session)`
- `read_freelancer_detail(freelancer_id, session)`
- `create_admin(admin, session)`
- `read_admins(session)`
- `read_admin(admin_id, session)`
- `create_client(client, session)`
- `read_clients(session)`
- `read_client(client_id, session)`
- `read_client_detail(client_id, session)`
- `create_profil(profil, session)`
- `read_profils(session)`
- `read_profil(profil_id, session)`
- `read_freelancer_profil(freelancer_id, session)`
- `update_profil(profil_id, new_data, session)`
- `create_annonce(annonce, session)`
- `read_annonces(session)`
- `read_annonce(annonce_id, session)`
- `read_freelancer_annonces(freelancer_id, session)`
- `update_annonce(annonce_id, new_data, session)`
- `delete_annonce(annonce_id, session)`
- `create_service(data, session)`
- `read_services(categorie, annonce_id, session)`
- `read_service(service_id, session)`
- `read_annonce_services(annonce_id, session)`
- `update_service(service_id, data, session)`
- `choose_service(service_id, data, session)`
- `mark_service_done(service_id, session)`
- `delete_service(service_id, session)`
- `upload_image(file)`
- `create_rating(data, session)`
- `read_ratings(session)`
- `read_rating(rating_id, session)`
- `read_freelancer_ratings(freelancer_id, session)`
- `get_freelancer_average_rating(freelancer_id, session)`
- `delete_rating(rating_id, session)`
- `create_report(data, session)`
- `read_reports(session)`
- `read_report(report_id, session)`
- `update_report_status(report_id, data, session)`
- `read_freelancer_reports(freelancer_id, session)`
- `read_client_reports(client_id, session)`
- `admin_list_pending_profils(session)`
- `admin_list_pending_annonces(session)`
- `admin_set_profil_status(profil_id, data, session)`
- `admin_set_annonce_status(annonce_id, data, session)`
- `get_stats(session)`
- `root()`

## Classes

- `LoginRequest`
- `RegisterRequest`
- `ProfilUpdate`
- `AnnonceUpdate`
- `ServiceRequest`
- `ServiceUpdate`
- `ServiceChooseRequest`
- `RatingRequest`
- `ReportRequest`
- `ReportStatusUpdate`
- `StatusUpdate`
