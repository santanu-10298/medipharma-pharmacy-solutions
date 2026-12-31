from datetime import datetime, date
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="Medi Pharma API",
    description="Backend API for Medi Pharma Inventory & Expiry Tracking (raydevops.store)",
    version="1.0.0",
)

# Enable CORS so the frontend can communicate with this API from any local port or raydevops.store
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class MedicineBase(BaseModel):
    name: str
    batch: str
    expiry_date: date
    stock: int
    price_inr: float


class MedicineResponse(MedicineBase):
    id: int
    status: str  # "Safe", "90 Days", or "Expired"


class LeadRequest(BaseModel):
    email: str
    pharmacy_name: Optional[str] = None
    action: str = "signup"  # "signup" or "login"


def calculate_status(expiry_date: date) -> str:
    days_left = (expiry_date - date.today()).days
    if days_left < 0:
        return "Expired"
    elif days_left <= 90:
        return "90 Days"
    return "Safe"


# In-memory sample dataset (swap with PostgreSQL/SQLite in production)
medicines_db: List[dict] = [
    {"id": 1, "name": "Amoxicillin 500mg", "batch": "A-2024", "expiry_date": date(2027, 6, 30), "stock": 140, "price_inr": 85.0},
    {"id": 2, "name": "Paracetamol 650mg", "batch": "P-202", "expiry_date": date(2027, 2, 20), "stock": 320, "price_inr": 32.0},
    {"id": 3, "name": "Cetrizine 10mg", "batch": "C-105", "expiry_date": date(2026, 9, 15), "stock": 45, "price_inr": 24.0},
    {"id": 4, "name": "Azithromycin 500mg", "batch": "AZ-88", "expiry_date": date(2027, 11, 10), "stock": 90, "price_inr": 120.0},
    {"id": 5, "name": "Pantoprazole 40mg", "batch": "PN-401", "expiry_date": date(2027, 3, 1), "stock": 210, "price_inr": 95.0},
]
next_id = 6
leads_db: List[dict] = []


@app.get("/api/health")
def health_check():
    return {"status": "ok", "service": "medi-pharma-api", "timestamp": datetime.utcnow().isoformat()}


@app.get("/api/medicines", response_model=List[MedicineResponse])
def list_medicines(
    search: Optional[str] = Query(default=None, description="Filter by medicine name or batch"),
    status: Optional[str] = Query(default=None, description="Filter by Safe, 90 Days, or Expired"),
):
    results = []
    for item in medicines_db:
        computed_status = calculate_status(item["expiry_date"])
        if search:
            term = search.lower()
            if term not in item["name"].lower() and term not in item["batch"].lower():
                continue
        if status and status.lower() != "all" and computed_status.lower() != status.lower():
            continue
        results.append({**item, "status": computed_status})
    return results


@app.post("/api/medicines", response_model=MedicineResponse, status_code=201)
def add_medicine(medicine: MedicineBase):
    global next_id
    new_item = {
        "id": next_id,
        **medicine.model_dump(),
    }
    medicines_db.append(new_item)
    next_id += 1
    return {**new_item, "status": calculate_status(new_item["expiry_date"])}


@app.delete("/api/medicines/{medicine_id}")
def delete_medicine(medicine_id: int):
    for i, item in enumerate(medicines_db):
        if item["id"] == medicine_id:
            medicines_db.pop(i)
            return {"message": f"Medicine {medicine_id} deleted"}
    raise HTTPException(status_code=404, detail="Medicine not found")


@app.post("/api/leads")
def submit_lead(lead: LeadRequest):
    leads_db.append({**lead.model_dump(), "created_at": datetime.utcnow().isoformat()})
    return {
        "message": f"Thanks! Request recorded for {lead.email}.",
        "total_leads": len(leads_db),
    }