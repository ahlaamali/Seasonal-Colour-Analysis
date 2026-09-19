"""
Input: your list of filenames.
Output: a count per colour.

navy: 3
olive: 3
grey: 3
cobalt: 2
...

The logic: parse each filename with your name_parse to get the colour, 
then count with a dict, same pattern as exercise 6.

Why it's useful right now. You have 27 files. 
Nine colours times three lightings should be 27, so that works out. But earlier when you printed the stems, cobalt and navy looked like they were missing a condition. This tells you for certain.

That matters because your day 9 test compares the same 
garment across all three lightings. A colour with only two photos can't be part of that comparison.

Test cases:

["navy_daylight", "navy_warm", "olive_daylight"]
→ navy: 2, olive: 1

Then run it on the real folder with your glob and see whether 
every colour has exactly 3.

**pathlib notes
"""
from pathlib import Path
from src.fileinput.filenameparser import name_parse_colour


folder = Path("data/raw")
colours = {}
count =0
for file in folder.glob("*.jpeg"):
    key= name_parse_colour(file.stem)
    if key not in colours:
        colours[key] =0
    colours[key]+=1
    
    """
 for colour,count in colours.items():
    print(f"{colour}: {count}")
   
    """
    
    
