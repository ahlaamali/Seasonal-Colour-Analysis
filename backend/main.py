
from fastapi import FastAPI, File, UploadFile,Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel 
from backend.analysis import analyze_photo
from backend.gemini_feature import recommend_colors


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
    analysis_data = analyze_photo(image_data,season,subSeason)
    
    result = analysis_data["result"]
    dominant_hex = analysis_data["dominant_hex"]
    
    recommendations = None
    
    if result["match"] >= 60:
        recommendations = recommend_colors(
            season=subSeason,
            dominant_hex=dominant_hex
        )
    print("Match:", result["match"])
    print("Recommendations:", recommendations)

    
    
    return {"result": result,
            "season":season,
            "subseason":subSeason,
            "recommendations": recommendations}



class RecommendationRequest(BaseModel):
    season: str
    dominant_hex: list[str]


@app.post("/colour-complements")
def get_color_recommendations(data: RecommendationRequest):

    try:
        result = recommend_colors(
            season=data.season,
            dominant_hex=data.dominant_hex
        )

        return result

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Could not generate colour recommendations."
        )
        
