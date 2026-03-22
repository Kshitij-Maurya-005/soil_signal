from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import uvicorn
from analyzer import analyze_strip
from advisory import get_advice
from database import init_db, save_reading, get_all_readings, seed_fake_readings

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    seed_fake_readings()
    yield

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/audio", StaticFiles(directory="audio"), name="audio")

@app.get("/")
def root():
    return {"status": "SoilSignal API running"}

@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    lat: float = 14.6819,
    lng: float = 77.6006
):
    image_bytes = await file.read()
    result = analyze_strip(image_bytes)
    advice = get_advice(pH=result["pH"], nitrogen=result["nitrogen"])
    result["advice"] = advice

    save_reading(
        lat=lat, lng=lng,
        pH=result["pH"],
        nitrogen=result["nitrogen"],
        phosphorus=result["phosphorus"],
        potassium=result["potassium"],
        pH_label=result["pH_label"]
    )

    return result

@app.get("/readings")
def readings():
    return get_all_readings()

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)