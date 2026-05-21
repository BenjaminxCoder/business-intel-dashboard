from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from scraper.scraper import fetch_businesses, save_to_csv
import pandas as pd
import os
import glob

app = FastAPI(title="Business Intel Dashboard")

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


def get_latest_csv():
    files = glob.glob("data_*.csv")
    if not files:
        return None
    return max(files, key=os.path.getctime)


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    csv_file = get_latest_csv()
    businesses = []
    category = ""
    city = ""

    if csv_file:
        df = pd.read_csv(csv_file)
        businesses = df.fillna("N/A").to_dict(orient="records")
        parts = csv_file.split("_")
        category = parts[1] if len(parts) > 1 else ""
        city = parts[2] if len(parts) > 2 else ""

    return templates.TemplateResponse(request, "index.html", {
        "request": request,
        "businesses": businesses,
        "count": len(businesses),
        "category": category,
        "city": city
    })


@app.post("/scrape", response_class=HTMLResponse)
async def scrape(request: Request):
    form = await request.form()
    category = str(form.get("category", "restaurant"))
    city = str(form.get("city", "Seattle"))
    max_results = int(str(form.get("max_results", 50)))

    businesses = fetch_businesses(category, city, max_results)
    save_to_csv(businesses, category, city)

    return templates.TemplateResponse(request, "index.html", {
        "request": request,
        "businesses": businesses,
        "count": len(businesses),
        "category": category,
        "city": city
    })


@app.get("/export")
async def export():
    csv_file = get_latest_csv()
    if not csv_file:
        return {"error": "No data available"}
    return FileResponse(csv_file, media_type="text/csv", filename=csv_file)