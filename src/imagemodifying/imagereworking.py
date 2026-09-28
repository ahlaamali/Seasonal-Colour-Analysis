
"""
open with Pillow, exif transpose[ImageOps], convert to NumPy array, resize longest side to 512
"""
from PIL import Image, ImageOps
from pathlib import Path
import numpy as np
from src.imagemodifying.crop import center_crop
#reformats images and turns it into an array. saves from having to do steps over and over.
def image_load(file_path):
    img = Image.open(file_path)

    image_reworked = ImageOps.exif_transpose(img).convert("RGB")
    image_reworked.thumbnail((512, 512))

    return np.array(image_reworked)    

