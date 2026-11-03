from src.seasons import SEASONS

from src.clustering.cluster_calculations import filter_small_clusters,weighted_rgb_pair
from src.color.color_calculations import warmth,lightness,chroma,rgb_to_lab,restrict_value

def analyze(clusters,season,subSeason):
    kept = filter_small_clusters(clusters)
    colour = weighted_rgb_pair(kept)
    lab = rgb_to_lab(colour) 
    
    w = warmth(lab)
    l = lightness(lab)
    c = chroma(lab)
    
    ranked = season_match(w, l, c,season, subSeason)

    best = ranked[0]

 
    return {
        "colour": tuple(float(x) for x in colour),
        "best_match": best["subseason"],
        "season": best["season"],
        "match": float(best["score"] * 100),
        "low in": best["weakest"]
    }    


    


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



def season_match(warmth,lightness,chroma,season, subSeason):
    results=[]
    ranges = SEASONS[season][subSeason]
         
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
        key=lambda x: x[1] 
            )
            

    results.append({
        "season": season,
        "subseason": subSeason,
        "score": float(average),
        "weakest": weakest[0]
            })

    
    return sorted(results,key=lambda x: x["score"],reverse=True) 
        