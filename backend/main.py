
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "My seasonal colour analysis API is working!"}


@app.get("/season")
def get_season():
    return {"season": "Winter"}


@app.post("/upload")
async def get_upload(file: UploadFile = File(...)):
    image_data = await file.read()
    return {"message": "Image was uploaded!"}