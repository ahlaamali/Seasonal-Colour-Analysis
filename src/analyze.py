import argparse
import json
from pathlib import Path

from src.imagemodifying.imagereworking import image_load
from src.whitebalance.lightingfunction import max_rgb
from src.clustering.extraction import extract_clusters
from src.scoring.pipelinesimulation import analyze
from src.fileinput.filenameparser import name_parse
"""
Goal for project:
The user chooses their seasonal palette → the program analyzes their garment → it reports how well the garment fits that season.


"""
def main():
   parser = argparse.ArgumentParser() #intialize a parser
   #tell it what you need from the user
   parser.add_argument("--season",choices=["Winter","Autumn","Spring","Summer"]) #tells python what input I want  and specifies the choices available
   parser.add_argument("path")
   args = parser.parse_args() #collect user input
   folder = Path(args.path)
   for file in folder.glob("*.jpeg"):
    img = image_load(file)
    adjusted = max_rgb(img)
    clusters = extract_clusters(adjusted)
    result = analyze(clusters,args.season) #args.season and args.path are user inputted arguments
    #print(json.dumps(result)) #converts the Python list into a JSON array i.e readable string
    f = open(f"{file.stem}.json", "x")
    with open(f"{file.stem}.json", "a") as f:
        f.write(json.dumps(result))

        


    
   

    """
    Format example:uv run python3 -m src.analyze data/raw/ --season Winter <-- 
    for each image check how well it compares to Winter season

    """
if __name__ == "__main__":
    main()