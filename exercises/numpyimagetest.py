import numpy as np
"""
Convert code to png image.

from PIL import Image

create an image by:
name = Image.new(params)
img.show() <-- display image
"""


array =np.full((100,100,3),128,dtype=np.uint8)
array[0:20,0:20] = [255,0,0]
print(array)


