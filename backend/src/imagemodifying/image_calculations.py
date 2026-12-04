import numpy as np
from PIL import Image, ImageOps
from pathlib import Path


def image_load(file_path):
    img = Image.open(file_path)

    image_reworked = ImageOps.exif_transpose(img).convert("RGB")
    image_reworked.thumbnail((512, 512))

    return np.array(image_reworked)    


def normalize(degrees):
    final_num = (degrees % 360 + 360) % 360
    return final_num



def circular_distance(colour_one,colour_two):
    result=abs(colour_one-colour_two)
    if(result>180):
        result=result-360
    return abs(result)




def center_crop(img,size):
    row = img.shape[0]
    column = img.shape[1]
    
    column_start = (int)(column-size)//2
    row_start  =(int)(row-size)//2
    
    column_end  = column_start+size
    row_end = row_start+size
   
    
    return img[row_start:row_end, column_start:column_end]


