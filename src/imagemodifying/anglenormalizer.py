"""
For colour wheels, where a colours hue is depends on position on the wheel, in
degrees.

My warmth function takes a hue angle and returns 0 to 1. 
Warm hues around orange and yellow score high, cool blues score low.

Thus, I need to measure how far a hue sits from "warm." 
That's a distance on the circle, so it needs circular distance

"""

from src.color.clamp import restrict_value

def normalize(degrees):
    final_num = (degrees % 360 + 360) % 360
    return final_num


#print(normalize(-90)) wll procudes 270




def circular_distance(colour_one,colour_two):
    result=abs(colour_one-colour_two)
    if(result>180):
        result=result-360
    return abs(result)

#print(circular_distance(90, 90))