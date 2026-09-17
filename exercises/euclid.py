"""
Autumn palette:
https://meancreative.com/7-autumn-colour-palettes-hex-codes

Input is r,g,b colour, determine the euclidean distance and return the nearest match to the autumn palette
Determine the distance between the input against the array, the match with the smallest distance determines the shade.

add caclulations to list
organize list from ascending with lambda, return the first element

math.sqrt((r2 - r1)**2 + (g2 - g1)**2  +(b2-b1)**2 )

"""
import math

AUTUMN_PALETTE = [
    ("black",     (0, 0, 0)),        # #000000
    ("navy",      (10, 20, 60)),     # #0A143C
    ("charcoal",  (45, 45, 48)),     # #2D2D30
    ("burgundy",  (110, 20, 40)),    # #6E1428
    ("olive",     (107, 118, 55)),   # #6B7637
    ("forest",    (34, 70, 45)),     # #22462D
    ("cobalt",    (30, 80, 190)),    # #1E50BE
    ("red",       (200, 35, 40)),    # #C82328
    ("mauve",     (170, 130, 150)),  # #AA8296
    ("camel",     (195, 155, 105)),  # #C39B69
    ("grey",      (128, 128, 128)),  # #808080
    ("white",     (245, 245, 240)),  # #F5F5F0
]

def euclid(rgb_input): 
  calculations = []
  for name,value in AUTUMN_PALETTE:
       r_one,g_one,b_one = value #from list
       r_two, g_two, b_two = rgb_input #from input
       formula = math.sqrt((r_two - r_one)**2 + (g_two - g_one)**2  +(b_two-b_one)**2)
       calculations.append((name, formula))
       tlist =sorted(calculations, key=lambda x: x[1])
  return tlist[0][0]  



test_grey = (140, 140, 138) #closest to grey
test_dark_blue =(25, 35, 75)  #closest to navy
test = (25, 35, 75) #should retrn navy NOT black
test2 = (15, 18, 40)
test3 =(8, 10, 28)
print(euclid(test3)) 

       
      

       
       
   
        





