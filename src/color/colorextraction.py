

"""
checkpoint:
Taking one garment, measuring its colour three times under three different lights, 
and seeing how different the measurements are.

step 1: create a rgb to lab function:
--> lab conversion function, takes takes the dominant color from the image and converts it into lab for each color where lab is :
L    lightness, 0 to 100
a    green to red axis, roughly -128 to 127
b    blue to yellow axis, roughly -128 to 127

from skimage.color import rgb2lab

clusters = extract_clusters(img)
for rgb, count in clusters:
    lab = rgb2lab(np.array(rgb).reshape(1,1,3) / 255.0)[0,0]
    print(f"count {count}  Lab {np.round(lab, 1)}")

step 2:
1. Load the photo.
You have load_image for this. Pass it the path for that lighting condition.

2. Correct the lighting.
Pass the loaded image to max_rgb. You get a corrected array back.

3. Extract the dominant colour.
Pass the corrected image to extract_clusters. You get a list of (rgb, count) pairs. Use max with a lambda to pick the one with the highest count. Take [0] to get just the RGB.

4. Convert and print.
Pass the RGB to to_lab. Print the lighting name alongside L, a, and b.

The loop structure. You're doing those four steps three times, once per lighting. So you loop over the three lighting names, build the path inside the loop, and do all four steps inside it.

The path would be something like data/raw/mauve_ plus the lighting name plus .jpeg.

What the print should show.

daylight     L=62.1  a=6.3  b=2.1
warm         L=64.4  a=3.3  b=15.9
fluorescent  L=62.8  a=7.5  b=-0.2
"""
from skimage.color import rgb2lab
from src.clustering.extraction import extract_clusters
from PIL import Image, ImageOps
import numpy as np

def rgb_to_lab(rgb):
    arr = np.array(rgb, dtype=np.float64).reshape(1, 1, 3) / 255.0 #fakes a 1 by 1 pixel image so we can extract single colour with shape (3,)
    return rgb2lab(arr)[0, 0]                                      # dividing by 255.0 to scale the RGB values from the 0–255 range to the 0–1 range.
    #rgb2lab() converts the 3 color-channel values

#so we treat the image as a 1x1 , so when we return [0][0],row 0, column 0 is the only pixel that exists.
#Example:
# Take the navy RGB color → package it as a 1×1 image → convert its RGB channels to Lab → return the resulting Lab channels.