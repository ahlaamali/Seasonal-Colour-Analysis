
def rgb_to_hex(r: int ,g: int, b:int) -> str:
    if(r<0 or r > 255) or (g<0 or g > 255) or (b<0 or b > 255):
        raise ValueError("Input values must be between 0 and 255")
    r_result = f"{r:02x}"
    g_result = f"{g:02x}"
    b_result = f"{b:02x}"
    return(f"#{r_result}{g_result}{b_result}")
    
    
    
result = (rgb_to_hex(5, 5, 5))
#test = (hex(255))
#print(f"{4:x}")
print(result)
