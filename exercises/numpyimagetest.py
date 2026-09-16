import numpy as np
"""
Convert code to png image.

from PIL import Image

create an image by:
name = Image.new(params)

img.show() <-- display image

Can display array RGB :
Image.fromarray(arr).save("test.png")

PIL needs dtype to be uint8, so make sure to set arrays to that.

Image.NEAREST is important. The default resize blurs between pixels, and you want hard blocks so you can see the four distinct colours
im.resize((200, 200), Image.NEAREST)    inspecting a tiny array
im.resize((512, 384))                    shrinking a photo, use the default
"""
from PIL import Image
import numpy as np

array =np.full((100,100,3),128,dtype=np.uint8)

#array[0:20,0:20] = [255,0,0] grey box with red corner
array[:, :, 1] = 0 #shows magenta
img2 = np.array([
    [ [10, 20, 30],  [40, 50, 60]   ],
    [ [70, 80, 90],  [100,110,120]  ]     
], dtype=np.uint8)
img = Image.fromarray(img2)#shows image immediately.
im = img.resize((200, 200), Image.NEAREST)

im.show()
#or save it as a png 
# Image.fromarray(arr).save("test.png")

