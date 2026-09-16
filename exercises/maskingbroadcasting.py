"""
MASKING:
Need masking to zero in on a garment. If in store or taking a picture ,
the picture could be 60% garment, 40% floor or backgroud.

Here I am doing masking drills to learn the concept.

Masking:
arr = np.array([100,200,500,215])
mask = arr < 200

print(mask)
--> True, False, False, False

print(arr[mask])
--> [100]

Image with this shape:
np.full((100, 100, 3)

100 = columns
100 = rows
3 channels where, 0 = red, 1 = green, 2 = blue

img[:, :, 0]    red
img[:, :, 1]    green
img[:, :, 2]    blue


"""
from PIL import Image
import numpy as np

img = np.array([
    [[10, 20, 30],   [200, 20, 30]],
    [[70, 80, 90],   [30,  80, 90]]
], dtype=np.uint8)

mask = img[:,:,0]>50 #if red overpowers the other channels i.e warm lighting distorting

#mask = (img[:,:,1]>50) & (img[ :,:,0]<50) #checks if enough green, and not much red
"""
4 pixels in the array
[10, 20, 30]      top left pixel
[200, 20, 30]     top right pixel
[70, 80, 90]      bottom left pixel
[30, 80, 90]      bottom right pixel


print(img[mask])
print(img[mask].shape)
#confirm the shape is (N, 3)

print(mask.sum())
"""

#out = np.where(mask, 255, 0).astype(np.uint8) 
#
im = Image.fromarray(mask)
im = im.resize((200, 200), Image.NEAREST)
#im.show()

"""

np.where(condition, value_if_true, value_if_false)
So it is checking against the mask, which produdces a true , false array.
If the array value is true, switch to true value, 
if array value is false, switch to false value.

Order:
np.where(...) → creating array
Image.fromarray(...) → converting to pillow image
.resize(...) → Pillow method, only works after the conversion

Then either save or show.
"""

"""
You can chain conditions in masking:
mask = (img[:, :, 0] > 100) & (img[:, :, 2] < 100)

&    and
|    or
~    not
"""


"""
BROADCASTING:
arithmetic between arrays of different shapes, where the smaller one is applied across the larger, 
valid when the shapes match from the right or one of them is 1

The rule has two ways to pass at each position: the sizes are equal, or one of them is 1.
WORKS:
(50, 50, 3)
(50,  1, 3)     ✓ the 1 stretches to 50

ALSO WORKS:
(50, 50, 3)
        (3)     shorter, so missing dimensions are treated as 1
        
--> NumPy pads the left with 1s, making it (1, 1, 3), and then those 1s stretch

DOESN'T WORK:
(50, 50, 3)
(50, 25, 3)     ✗ 25 is not 1 and not 50, error


When doing arithmetic this is the order:
1. Cast up to float before maths:
img_float = img.astype(np.float64) --> Because uint8 wraps and truncates. You need room to work.


2. DO arithmetic

3. Cast down to uint8 after:
img_out = np.clip(result, 0, 255).astype(np.uint8)


For my app,
Images will arrive as uint8, so i must convert it to float64 prior to doing arithmetic.

Example flow:
img = load_image(path)                  uint8, from the file
img_f = img.astype(np.float64)          up, to do maths
corrected = img_f * scale               the work
out = np.clip(corrected, 0, 255).astype(np.uint8)    down, to save

Then:
pic = Image.fromarray(out)
pic = pic.resize((200,200), Image.NEAREST)


"""
test = np.full((50,50,3), 128,dtype=np.uint8)


multiple = np.array([1.0, 0.5, 0.5])
result= test *multiple
img_out = np.clip(result, 0, 255).astype(np.uint8)

pic = Image.fromarray(img_out)
pic = pic.resize((200,200), Image.NEAREST)
pic.show()
