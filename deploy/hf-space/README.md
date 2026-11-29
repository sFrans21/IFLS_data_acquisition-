---
title: HypertensAI Backend
emoji: 🩺
colorFrom: red
colorTo: blue
sdk: docker
app_port: 7860
pinned: false
---

Backend FastAPI HypertensAI (CatBoost + SHAP + narasi Groq).

- `GET /` : health check
- `POST /api/v1/analyze` : 12 fitur pasien, lihat `backend/api_server.py`
- Dokumentasi interaktif: `/docs`

Secret yang perlu diisi di Settings → Variables and secrets: `GROQ_API_KEY`.
