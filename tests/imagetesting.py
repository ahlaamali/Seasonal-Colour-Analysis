import cv2
import numpy as np
from PIL import Image
from pathlib import Path

"""
Load file path:
file =  Path("data/raw/navy_warm.jpeg")

Load the same photo with Pillow and with cv2.imread. Display both. Note that the OpenCV one looks blue
--> Pillow
img = Image.open("example.png")
img.show()  

-->CV2
cv2.imread(path, flag) --> loads the image
path: String path to the image file.
flag: Mode in which image is read. [optional]

cv2.imshow(window_name, img) --> Creates a GUI window and shows the image


OpenCV loads it as BGR
1. load the image with imread:
cv_image = cv2.imread(str(file)) --> returns a np array

2. CV2 uses BGR instead of RGB so to correct it we do:
**fixed = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)

Then open it:
Image.fromarray(fixed).show()
"""
#This is with pillow
file =  Path("data/raw/navy_warm.jpeg")
img = Image.open(file)
#img.show(), displays PIL o

#USING CV2
cv_image = cv2.imread(str(file))
fixed = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
Image.fromarray(fixed).show()