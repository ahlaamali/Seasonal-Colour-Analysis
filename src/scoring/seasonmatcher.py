"""
value = how light the season is
warmth = how warm the season is 0[cool] to 1.0 [very warm]
chroma = the intensity of the season
"""
from src.scoring.rangescore import range_score
from src.seasons import seasons_dictionary


def season_match(warmth,lightness,chroma):
    results=[]
    for season,range in seasons_dictionary.items():
        ranges= seasons_dictionary[season]
        low, high = ranges["warmth"]
        warmth_score = range_score(warmth,low,high)
        
        low,high = ranges["value"]
        value_score= range_score(lightness,low,high)
        
        low,high = ranges["chroma"]
        chroma_score = range_score(chroma,low,high)
        
        average = round((warmth_score+value_score+chroma_score)/3,2)
        
        weakest = min(
            ("warmth", warmth_score),
            ("value", value_score),
            ("chroma", chroma_score),
            key=lambda x: x[1] #this grabs the weakest of warmth,value, or chroma
        )
        

        results.append((season,float(average),weakest[0]))
    
    return sorted(results,key =lambda i: i[1],reverse=True) #To sort descendingly
        
        
#for season, score in season_match(0.9, 0.2, 0.2): #very warm and muted , therefore autumn wins
#    print(season, score)
    
    
#for season, score in season_match(0.9, 0.9, 0.9): #warm, vivid and light, thefore spring wins
#  print(season, score)
"""
Function logic:
grab the range for warmth
compute the range score for it

grab the range for value
coompute the range score for it

grab the range for chroma
compute the range score for it

then take the average of  the computed warmth,value,chroma.
add it to a list with its season as the key.

then at the very end return the dictionary, sorted in descending order
"""