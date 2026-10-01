import math
from src.imagemodifying.anglenormalizer import normalize,circular_distance
from src.color.clamp import restrict_value

def warmth(lab):
    l,a,b = lab
    if(math.sqrt(a**2+b**2)<10):
        return 0.5
    
    hue_angle = math.atan2(b,a)
    hue_degrees = normalize(math.degrees(hue_angle))
    score = 1 - (circular_distance(hue_degrees, 70) / 180)
    #Warm hues land near 40 to 100 degrees (orange/yellow)
    #So (40+100)/2 = 70, this is warmest point. Therefore, use 70 as the warm-center reference.
    #And as the score decreases from 70 gradually, it is more cool.

    return restrict_value(score,0,1) #Now restrict the score to be a range from 0 to 1
                                    #where 0 = cool , and 1 = warm
                                

def lightness(lab):
    l,a,b = lab
    score = l/100
    return restrict_value(score,0,1)


def chroma(lab):
    l,a,b = lab
    chroma = math.sqrt(a**2+b**2)
    chroma_normalized = (min(chroma, 100) / 100)
    return restrict_value(chroma_normalized,0,1)
