import json
from pathlib import Path
from src.fileinput.filenameparser import name_parse_colour
from src.clustering.cluster_calculations import extract_clusters
from src.scoring.score_calculations import analyze
from src.imagemodifying.image_calculations import image_load
folder = Path("data/raw/")

with open("data/labels.json","r") as f:
    catalog = json.load(f)



for image_path in folder.glob("*.jpeg"):
    colour = name_parse_colour(image_path.stem)
    season = catalog.get(colour)
    img = image_load(image_path)
    clusters = extract_clusters(img)
    print(image_path.name, colour, season)
    print(analyze(clusters, season))
    
    





#For each garment, find its photos, run extract_clusters and analyze










