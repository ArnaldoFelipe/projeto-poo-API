from fastapi import FastAPI
from application.core.database import Base, engine
from application.db import models
from application.controllers.despesa_controller import router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Api controle de fincanças"
)

app.include_router(router)