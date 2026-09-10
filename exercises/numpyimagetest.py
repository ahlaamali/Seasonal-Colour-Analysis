import numpy as np
"""
Convert code to png image.

from PIL import Image

create an image by:
name = Image.new(params)

img.show() <-- display image

Can display array RGB :
Image.fromarray(arr).save("test.png")

"""
from PIL import Image


array =np.full((100,100,3),128,dtype=np.uint8)

#array[0:20,0:20] = [255,0,0] grey box with red corner
array[:, :, 1] = 0 #shows magenta
img = Image.fromarray(array).show() #shows image immediately.

#or save it as a png 
# Image.fromarray(arr).save("test.png")

