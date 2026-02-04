

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c0dce676120849adbe3623731f5af69a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAyMDE0NjgsInAiOnsicm9hIjp7Im5zIjpbImRhNDVkNTE4LWY4ODctNDFhZC1hMDBlLTUyNmM5OWNjNGY0YiJdfSwicnciOnsibnMiOlsiZGE0NWQ1MTgtZjg4Ny00MWFkLWEwMGUtNTI2Yzk5Y2M0ZjRiIl19fSwicmlkIjoiMTljODI1ZjItNTA1OC00NTNmLWI0MDEtNGRiNGQzYmQ1ZWQwIn0.ZQnRwEkRixdH8tlPD5j2JimzY5Pbcn4bOn8I_QHd6lhnuaSQ7DbU2x9oP7PU35k0GJvx0bXyPRUdlV6mh1Z3DA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

