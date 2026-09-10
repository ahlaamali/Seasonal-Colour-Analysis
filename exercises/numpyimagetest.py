import numpy as np
"""
Convert code to png image

"""

array =np.full((100,100,3),128,dtype=np.uint8)
array[0:20,0:20] = [255,0,0]
print(array)

