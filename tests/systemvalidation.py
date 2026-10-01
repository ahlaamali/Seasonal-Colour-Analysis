import json
from pathlib import Path
from src.fileinput.filenameparser import name_parse_colour
from src.clustering.extraction import extract_clusters
from src.scoring.pipelinesimulation import analyze
from src.imagemodifying.imagereworking import image_load
folder = Path("data/raw/")

with open("data/labels.json","r") as file:
    catalog = json.load(file)



for file in folder.glob("*.jpeg"):
    colour = name_parse_colour(file.stem)
    season = catalog.get(colour)
    img = image_load(file)
    clusters = extract_clusters(img)
    print(file.name, colour, season)
    print(analyze(clusters,season))
    

    
    





#For each garment, find its photos, run extract_clusters and analyze










