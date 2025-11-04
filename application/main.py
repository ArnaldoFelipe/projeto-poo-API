from fastapi import FastAPI

from application.core.database import Base, engine

from application.db import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI()