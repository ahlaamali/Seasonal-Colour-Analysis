from src.seasons import seasons_dictionary

from src.clustering.cluster_calculations import filter_small_clusters,weighted_rgb_pair
from src.color.color_calculations import warmth,lightness,chroma,rgb_to_lab,restrict_value

def analyze(clusters, chosen_season):
    kept = filter_small_clusters(clusters)
    colour = weighted_rgb_pair(kept)
    lab = rgb_to_lab(colour) 
    
    w = warmth(lab)
    l = lightness(lab)
    c = chroma(lab)
 
    ranked = season_match(w, l, c)
    print(ranked)
    for season, score, weakest in ranked:
        if season == chosen_season:
            return {
                "colour": tuple(float(x) for x in colour), #agenetic tool help to convert numpy arrays to float values
                "match": float(score * 100),
                "low in": weakest,
                "best_match": ranked[0][0],
            }
    return next(
        (s, score, weakest)
        for s, score, weakest in ranked
        if s == chosen_season
)

    

 
 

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
            key=lambda x: x[1] 
        )
        

        results.append((season,float(average),weakest[0]))
    
    return sorted(results,key =lambda i: i[1],reverse=True) 
        