import numpy as np
import math

from skimage.color import rgb2lab
from src.imagemodifying.image_calculations import normalize,circular_distance

def rgb_to_lab(rgb):
    arr = np.array(rgb, dtype=np.float64).reshape(1, 1, 3) / 255.0 
    return rgb2lab(arr)[0, 0]                                      



def restrict_value(value, low, high):
    if(value<low):
        return low
    elif(value>high):
        return high
    else:
        return value
    
    

def color_count(pixels:list[tuple]):
    count :dict = {}
   
     
    for pixel in pixels:
        key=pixel
        if key not in count:
            count[pixel]=0
        count[pixel]+=1
        
        
    best_color = ""
    best_count = 0
    
    for color , amount  in count.items():
        if amount > best_count:
            best_color = color
            best_count = amount
    return best_color
    

      
        
def warmth(lab):
    l,a,b = lab
    if(math.sqrt(a**2+b**2)<10):
        return 0.5
    
    hue_angle = math.atan2(b,a)
    hue_degrees = normalize(math.degrees(hue_angle))
    score = 1 - (circular_distance(hue_degrees, 70) / 180)

    return restrict_value(score,0,1) 
                                

def lightness(lab):
    l,a,b = lab
    score = l/100
    return restrict_value(score,0,1)


def chroma(lab):
    l,a,b = lab
    chroma = math.sqrt(a**2+b**2)
    chroma_normalized = (min(chroma, 100) / 100)
    return restrict_value(chroma_normalized,0,1)



def pixel_to_percent(pixels):
    total =0
    result =[]
    for number in pixels:
        total +=number
    
    for pixel in pixels:
        percent = (pixel/total)*100
        result.append(round(percent,1)) 
    return result
