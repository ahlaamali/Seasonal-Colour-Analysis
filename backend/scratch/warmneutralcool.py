def simple_tone_check(r: int, g:int, b:int)-> str:
    result : str =""
    if(r<0 or r>255) or (g<0 or g>255) or (b<0 or b>255):
        raise ValueError("Input values should be greater than 0 or less than or equal to 255.")
    if(r>b):
        result = "Warm tone."
    elif(r<b):
            result = "Cool tone."
    elif(r==b):
        result ="Neutral tone."
    return result


print(simple_tone_check(101, 0, 100))
