from pathlib import Path

folder = Path("data/raw/")
#function takes file name written in this form color_lighting and splits it
# to seperate color and name


def name_parse(file_name):
    pieces = file_name.split("_")
    colour = pieces[0]
    lighting = pieces[-1]
    return (colour, lighting)


def name_parse_colour(file_name):
    pieces = file_name.split("_")
    colour = pieces[0]
    return (colour)
    
    
def name_parse_lighting(file_name):
    pieces = file_name.split("_")
    lighting = pieces[-1]
    return (lighting)

"""
NAME_PARSE IN ACTION
for file in folder.glob("*.jpeg"):
    print(name_parse_colour(file.stem))
"""
