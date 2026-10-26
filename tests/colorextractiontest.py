from PIL import Image
from pathlib import Path
from src.clustering.cluster_calculations import extract_clusters
from src.whitebalance.lighting_calculations import max_rgb
from src.color.color_calculations import rgb_to_lab
from src.imagemodifying.image_calculations import image_load

import numpy as np
import math

for lighting in ["daylight", "warm", "fluorescent"]:
    path = Path(f"data/raw/mauve_{lighting}.jpeg")
    img = image_load(path)
    corrected = max_rgb(img)
    clusters = extract_clusters(corrected)
    dominant_rgb = max(clusters, key=lambda x: x[1])[0]
    lab = rgb_to_lab(dominant_rgb)
    print(f"{lighting:<12} L={lab[0]:.1f}  a={lab[1]:.1f}  b={lab[2]:.1f}")
    """Formatting: So "daylight" prints as
    "daylight " with four trailing spaces, and "warm" prints as "warm " with eight spaces. 
    It makes the three rows line up neatly"""
    
    