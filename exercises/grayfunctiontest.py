"""

[ ] Apply gray_world to a warm indoor photo
[ ] Save before and after side by side using np.hstack
[ ] Print per channel means before and after for three photos of the same garment under three lights
[ ] Write down the spread across those three sets, both before and after correction


Steps:
file = Path("data/raw/navy_daylight.jpeg")     a location
pil = Image.open(file)                          a Pillow image
img = np.array(pil)                             a NumPy array, (H, W, 3)

Stack:
a = np.array([-1, -2, -3])
b = np.array([4, 5, 6])

res = np.hstack((a, b))

**For hstack, the array needs to be the same size.

"""


from lightingfunction import grey_world
from PIL import Image
from pathlib import Path
import numpy as np

file_warm = Path("data/raw/mauve_warm.jpeg")
file_daylight = Path("data/raw/mauve_daylight.jpeg")

original_daylight = Image.open(file_daylight)
img_daylight = np.array(original_daylight)

original = Image.open(file_warm)
img_original = np.array(original)
img_changed = grey_world(img_original)


res = np.hstack([img_changed,original])
image_converted = Image.fromarray(res)

#image_converted.show()

channel_original = img_original.mean(axis=(0,1))
channel_changed = img_changed.mean(axis=(0,1))

print(channel_original)
print(channel_changed)











