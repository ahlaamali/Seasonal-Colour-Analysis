
from PIL import Image
import numpy as np
from PIL import Image,ImageOps
from io import BytesIO
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.whitebalance.lighting_calculations import max_rgb
from src.clustering.cluster_calculations import extract_clusters
from src.scoring.score_calculations import analyze


def analyze_photo(image_data:bytes,season:str, subSeason:str):
    img = Image.open(BytesIO(image_data))
    image_reworked = ImageOps.exif_transpose(img).convert("RGB")
    image_reworked.thumbnail((512, 512))
    
    corrected_image = np.array(image_reworked)    
    adjusted = max_rgb(corrected_image)
    clusters = extract_clusters(adjusted)
    dominant_hex = [
    "#{:02X}{:02X}{:02X}".format(*map(round, centroid))
    for centroid, count in clusters
]
    
    result = analyze(clusters,season,subSeason)

    
    
    print("Analysis result:", result)
    return {
        "result": result,
        "dominant_hex": dominant_hex
    }

    
