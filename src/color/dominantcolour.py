#counts how often each colour appears and returns the most frequent one as an (r, g, b) tuple, wil be used directly
def colour_count(pixels:list[tuple]):
    count :dict = {}
   
     
    for pixel in pixels:
        key=pixel
        if key not in count:
            count[pixel]=0
        count[pixel]+=1
        
        
    best_colour = ""
    best_count = 0
    
    for color , amount  in count.items():
        if amount > best_count:
            best_colour = color
            best_count = amount
    return best_colour
    
    
print(colour_count([(255,0,0), (255,0,0), (0,0,255)]))
        
        
        
    

    
    
