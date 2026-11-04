
from fastapi import FastAPI, File, UploadFile,Form
from fastapi.middleware.cors import CORSMiddleware
from analysis import analyze_photo

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://ahlaamali.github.io",
        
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
async def get_upload(
    file: UploadFile = File(...),
    season: str = Form(...),
    subSeason: str = Form(...)

):
    image_data = await file.read()
    result = analyze_photo(image_data,season,subSeason)

    
    
    return {"result": result,
            "season":season,
            "subseason":subSeason}

