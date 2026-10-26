
from PIL import Image
from pathlib import Path
import numpy as np
from src.fileinput.filenameparser import name_parse_lighting,name_parse_colour
from src.scoring.score_calculations import analyze

from src.imagemodifying.image_calculations import image_load
from src.clustering.cluster_calculations import extract_clusters

def scale_from(path):
    grey = np.array(Image.open(path)).mean(axis=(0,1))
    return grey.mean() / grey

SCALES = {
    "warm":        scale_from("data/raw/grey_warm.jpeg"),
    "daylight":    scale_from("data/raw/grey_daylight.jpeg"),
    "fluorescent": scale_from("data/raw/grey_fluorescent.jpeg"),
}



folder = Path("data/raw")

for file in sorted(folder.glob("*.jpeg")):
    colour = name_parse_colour(file)
    lighting = name_parse_lighting(file)

    img = image_load(file)
    scale = SCALES[lighting]
    corrected = np.clip(img * scale, 0, 255).astype(np.uint8)

    # then the rest of the pipeline
    clusters = extract_clusters(corrected)
    result = analyze(clusters, "Winter")
    print(colour, lighting, result)