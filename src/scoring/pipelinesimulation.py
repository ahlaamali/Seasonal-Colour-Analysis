import math
from src.color.clamp import restrict_value
from src.scoring.seasonmatcher import season_match
from src.clustering.weigihtedrgbpair import weighted_rgb_pair
from src.clustering.filtersmallclusters import filter_small_clusters


"""
This is similauted flow of how my app will work:
warmth, lightness, chroma
    Take one colour, return how warm, how light, and how vivid it is.
    Each is a number from 0 to 1.

analyze
    Takes a list of colours with their pixel counts, plus the season
    the user picked.
    Filters out the small clusters so noise does not skew the result.
    Weight averages the survivors into one colour.
    Measures that colour on the three axes.
    Scores it against every season, then returns how well it matched
    the one the user chose.

apply_cast
    Shifts every colour as if the lighting changed.
    Used to check whether the same garment still scores the same
    under a warm bulb or a fluorescent light.
    
def warmth(rgb): #extract warmth 
    r, g, b = rgb
    return restrict_value(((r - b) / 255 + 1) / 2, 0.0, 1.0)

def lightness(rgb):#extract lgih
    r, g, b = rgb
    return restrict_value(((r + g + b) / 3) / 255, 0.0, 1.0)

def chroma(rgb):
    r, g, b = rgb
    return restrict_value((max(r,g,b) - min(r,g,b)) / 255, 0.0, 1.0)



"""
from src.color.threeaxes import warmth,lightness,chroma
from src.color.colorextraction import rgb_to_lab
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

    
 
#colours = [
 #   ((255, 0, 0), 500),
 #   ((0, 255, 0), 300),
 #   ((0, 0, 255), 200)#
#]
colours = [
    ((10, 20, 60), 4200),    # navy
]
#print(analyze(colours, "Winter"))


 
 
 
def apply_cast(clusters, r_mult, g_mult, b_mult):
    shifted = []
    for (r, g, b), count in clusters:
        shifted.append((
            (restrict_value(r * r_mult, 0, 255),
             restrict_value(g * g_mult, 0, 255),
             restrict_value(b * b_mult, 0, 255)),
            count
        ))
    return shifted
