# 📍 Business Intel Dashboard

A full-stack business intelligence tool that fetches local business data 
from OpenStreetMap and displays it in a clean, searchable dashboard 
with one-click CSV export.

Built by **Benjamin Torres** · [GitHub](https://github.com/BenjaminxCoder) 
· [Contact](mailto:dev.benML@outlook.com)

---

## 🎯 What This Does

- Fetches real local business data (restaurants, cafes, bars, gyms, etc.)
- Displays results in a live dashboard with name, address, phone, website, 
  and hours
- Exports clean CSV data with one click
- Works for any city — Seattle, Bellevue, New York, Chicago, anywhere

## 🖥️ Live Demo

![Dashboard Screenshot](screenshot.png)

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Scraping | OpenStreetMap Overpass API |
| Backend | FastAPI + Python |
| Data Processing | Pandas |
| Frontend | Jinja2 Templates + CSS |
| Export | CSV via FastAPI FileResponse |

---

## 🚀 Quick Start

**1. Clone the repo**
```bash
git clone https://github.com/BenjaminxCoder/business-intel-dashboard.git
cd business-intel-dashboard
```

**2. Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the server**
```bash
uvicorn main:app --reload
```

**5. Open your browser**