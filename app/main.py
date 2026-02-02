from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.routers import pdf_ops
import os

app = FastAPI(title="iLovePDF Clone")

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Templates
templates = Jinja2Templates(directory="app/templates")

# Include routers
app.include_router(pdf_ops.router, prefix="/api")

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/merge")
async def merge_page(request: Request):
    return templates.TemplateResponse("merge.html", {"request": request})

@app.get("/split")
async def split_page(request: Request):
    return templates.TemplateResponse("split.html", {"request": request})

@app.get("/organize")
async def organize_page(request: Request):
    return templates.TemplateResponse("organize.html", {"request": request})

# Ensure upload/download directories exist
os.makedirs("app/uploads", exist_ok=True)
os.makedirs("app/downloads", exist_ok=True)
