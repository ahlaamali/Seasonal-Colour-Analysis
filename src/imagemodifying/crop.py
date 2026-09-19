"""

def center_crop(img, size):
where arr is the image 
it is a 1:1 ratio of column and row
calculation:
New image starts from:
column_start = (original_size - preferred_size) /2 
row_start = (original_size - preferred_size) /2 

New image ends from:
column_end = (column_start)+size
row_end = (row_start)+size

For function only:
just do one each calculation. 

From the array received to get the columns:
array.shape[0]
array.shape[1]

Then return the new dimension from calculation:
array[row_start:row_end, col_start:col_end]

"""

import numpy as np
from PIL import Image

def center_crop(img,size):
    #array_size = img.shape
    row = img.shape[0]
    column = img.shape[1]
    
    column_start = (int)(column-size)//2
    row_start  =(int)(row-size)//2
    
    column_end  = column_start+size
    row_end = row_start+size
   
    
    return img[row_start:row_end, column_start:column_end]



array =np.full((100,100,3),128,dtype=np.uint8)
array[0:20,0:20] = [0,0,255]
new_image = center_crop(array,50)

#print(new_image.shape)  
#img = Image.fromarray(new_image).show()
#print(center_crop(np.zeros((300, 700, 3), dtype=np.uint8), 50).shape)