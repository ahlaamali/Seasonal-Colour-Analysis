
def restrict_value(value, low, high):
    if(value<low):
        return low
    elif(value>high):
        return high
    else:
        return value
    
    
#print(restrict_value(50, 0, 255))
