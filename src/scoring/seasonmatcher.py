"""
value = how light the season is
warmth = how warm the season is 0[cool] to 1.0 [very warm]
chroma = the intensity of the season
"""
from src.scoring.rangescore import range_score

seasons_dictionary = {
    "Winter": {"warmth": (0.0, 0.4), "value": (0.0, 0.5), "chroma": (0.6, 1.0)},
    "Spring": {"warmth": (0.6, 1.0), "value": (0.5, 1.0), "chroma": (0.6, 1.0)},
    "Autumn": {"warmth": (0.8, 1.0), "value": (0.0, 0.5), "chroma": (0.0, 0.4)},
    "Summer": {"warmth": (0.0, 0.4), "value": (0.5, 1.0), "chroma": (0.0, 0.4)}
    
}

"""
When provided warmth,value, and chroma, this function will find the season
best matching it by computing the range score for warmth,value and chroma.
Then taking the average of the computed scores and seeing which season it 
best aligns with. 

"""
def season_match(warmth,value,chroma):
    results=[]
    for season,range in seasons_dictionary.items():
        ranges= seasons_dictionary[season]
        low, high = ranges["warmth"]
        warmth_score = range_score(warmth,low,high)
        
        low,high = ranges["value"]
        value_score= range_score(value,low,high)
        
        low,high = ranges["chroma"]
        chroma_score = range_score(chroma,low,high)
        
        average = round((warmth_score+value_score+chroma_score)/3,2)
        results.append((season,average))
    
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