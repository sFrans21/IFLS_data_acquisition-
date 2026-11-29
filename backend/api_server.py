from fastapi import FastAPI, HTTPException
from typing import Literal
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware
# Import fungsi sakti lu yang barusan kelar
from backend.services.analysis_service import run_full_clinical_analysis

# Inisialisasi Aplikasi API
app = FastAPI(
    title="Hypertension CDSS API",
    description="Sistem Pendukung Keputusan Klinis untuk Deteksi Hipertensi berbasis XAI dan RAG",
    version="1.0.0"
)


# Buka gerbang CORS biar Frontend (React/Next.js) lu nanti bisa nembak API ini tanpa diblokir
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# DEFINISI PAYLOAD (Validasi Data Otomatis)
# ==========================================
Biner = Literal[0, 1]

# 12 fitur, nama & urutan = feature_names model CatBoost
class PatientPayload(BaseModel):
    age: float = Field(ge=0, le=120)
    is_female: Biner
    bmi: float = Field(gt=0, le=100)
    has_tobacco: Biner
    has_diabetes: Biner
    has_high_cholesterol: Biner
    has_kidney_disease: Biner
    has_stroke: Biner
    has_fried_food: Biner
    has_noodles: Biner
    has_fast_food: Biner
    active_status: Biner

# ==========================================
# ENDPOINT UTAMA
# ==========================================
@app.post("/api/v1/analyze", tags=["Clinical Analysis"])
async def analyze_patient(patient_data: PatientPayload):
    """
    Endpoint menerima 12 fitur pasien dari Frontend,
    lalu menjalankan Prediksi ML, Analisis SHAP, dan Narasi Groq LLM.
    """
    try:
        # Ubah data dari Pydantic Model menjadi Dictionary biasa
        patient_dict = patient_data.model_dump()
        
        # Eksekusi pipa integrasi lu!
        result = run_full_clinical_analysis(patient_dict)
        
        return result
        
    except Exception as e:
        # Kalau ada error di dalam fungsi, langsung lempar HTTP 500
        raise HTTPException(status_code=500, detail=str(e))

# Endpoint buat ngecek server nyala atau nggak
@app.get("/", tags=["Health Check"])
async def root():
    return {"message": "Server CDSS Hipertensi Menyala!"}