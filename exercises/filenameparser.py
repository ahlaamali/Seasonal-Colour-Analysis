from pathlib import Path

folder = Path("data/raw/")
#function takes file name written in this form color_lighting and splits it
# to seperate color and name



def name_parse(file_name):
    pieces = file_name.split("_")
    colour = pieces[0]
    lighting = pieces[-1]
    return (colour, lighting)
    
    


"""
NAME_PARSE IN ACTION
for file in folder.glob("*.jpeg"):
    print(name_parse(file.stem))
"""
