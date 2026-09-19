from src.color.clamp import restrict_value


def range_score(value,low,high,falloff=0.2):
    score =0
    distance = 0
    fraction =0
    
    if (value >=low) and (value <= high):
       score = 1.0
    
    elif (value < low):
        distance = low - value
        fraction = distance/falloff
        score = 1-fraction
        
    elif (value>high):
        distance = value - high
        fraction = distance/falloff
        score = 1-fraction
        
    score = restrict_value(score, 0.0, 1.0)
    return score
        
    


#print(round(range_score(0.6, 0.6, 1.0),2))
    