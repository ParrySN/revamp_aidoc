# app.py
from fastapi import FastAPI
from api import router

app = FastAPI(
    title="Image Quality Checker API",
    description="API for checking image quality using TensorFlow Lite model",
    version="1.0.0"
)

# Include API routes
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
