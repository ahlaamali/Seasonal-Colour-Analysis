def pixel_to_percent(pixels: list[int] ) -> list:
    total: int =0
    result :list[int]=[]
    for number in pixels:
        total +=number
    
    for pixel in pixels:
        percent = (pixel/total)*100
        result.append(round(percent,1)) #to format the percent without the need of converting to a string
    return result


test = [4200, 300, 88, 12]

print(pixel_to_percent(test))