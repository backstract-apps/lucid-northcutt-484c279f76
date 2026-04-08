

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7900d268946d4c5b8cd1bbc68ead90f4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU2NTQzOTMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2ZDNmLWFlMDEtN2JhOS05YzY2LTYzNWFjNjY1M2FjNyJdfSwicnciOnsibnMiOlsiMDE5ZDZkM2YtYWUwMS03YmE5LTljNjYtNjM1YWM2NjUzYWM3Il19fSwicmlkIjoiNDViNTU5ZjQtZWU3Mi00OGIyLTk5ZTYtYmVlMTc2Yjk3ZDlhIn0.rIEdb8YDB_qOxjPNRkvKLuioRfythSvDVouM5PCo9vgNe3Ydv8op27bSdGA7fcMUzpocemrZ-My6KYaFTKYDCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

