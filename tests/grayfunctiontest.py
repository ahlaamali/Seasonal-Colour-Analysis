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


from src.whitebalance.lighting_calculations import grey_world
from PIL import Image
from pathlib import Path
import numpy as np

grey_warm = np.array(Image.open("data/raw/grey_warm.jpeg"))
target = grey_warm.mean()          # 124.28
scale_warm = target / grey_warm         # [0.930, 0.989, 1.095]


file_warm = Path("data/raw/mauve_warm.jpeg")
#file_daylight = Path("data/raw/mauve_daylight.jpeg")

#original_daylight = Image.open(file_daylight)
#img_daylight = np.array(original_daylight)



original = Image.open(file_warm)
img_original = np.array(original)
corrected = np.clip(img_original * scale_warm, 0, 255).astype(np.uint8)

print(img_original.mean(axis=(0,1)))
print(corrected.mean(axis=(0,1)))

res = np.hstack([corrected,img_original])
image_converted = Image.fromarray(res)

#image_converted.show()

#channel_original = img_original.mean(axis=(0,1))
#channel_changed = img_changed.mean(axis=(0,1))

#print(channel_original)
#print(channel_changed)











