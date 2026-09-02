#to restrict a value to either a ceiling or floor to make it stay inside a usable range

def restrict_value(value, low, high):
    if(value<low):
        return low
    elif(value>high):
        return high
    else:
        return value
    
    
#print(restrict_value(50, 0, 255))
