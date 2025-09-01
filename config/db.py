from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient



MONGO_URI =  "mongodb+srv://<Username_DB>:<DB_Passowrd>cluster0.flt2skd.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

conn = MongoClient(MONGO_URI)