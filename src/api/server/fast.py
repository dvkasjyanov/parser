import inspect
import os
import sys
from dotenv import load_dotenv
from fastapi import FastAPI

from utils.config import Config
from database.database import Database

from api.endpoints.analytical import *
from api.endpoints.technical import technical_router

# from sender.sender import Sender


load_dotenv()
config = Config()

current_dir = os.path.dirname(os.path.abspath(
    inspect.getfile(inspect.currentframe())))  # type: ignore
parent_dir = os.path.dirname(current_dir)  # type: ignore
sys.path.insert(0, parent_dir)  # type: ignore
sys.path.append("./src")

app = FastAPI()

db = Database()
db.connect()
# s = Sender()
# s.connect()
# app.state.sender = s
app.state.db = db

app.include_router(applicant_router)
app.include_router(vacancy_router)
app.include_router(progress_router)
app.include_router(analytics_router)
app.include_router(optimization_router)

app.include_router(technical_router)

