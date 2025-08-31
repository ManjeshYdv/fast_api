from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure



MONGO_URI =  "mongodb+srv://manjeshydv:bWFuamVzaDEyMw==@cluster0.flt2skd.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

conn = MongoClient(MONGO_URI)