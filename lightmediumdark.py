def bright_check(r:int, g: int,b: int)->str:
    average:int = (r+g+b)/3
    check:str = ""
    if (average<0 or average>255):
        raise ValueError("Error in input values")
    if(average>=0 and average<85):
        check ="dark"
    elif(average>=85 and average <170):
        check = "medium"
    elif(average>=170 and average <= 255):
        check = "light"
    return check


print(bright_check(-50, -50, -50))