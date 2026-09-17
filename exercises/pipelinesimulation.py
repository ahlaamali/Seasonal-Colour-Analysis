import math
from clamp import restrict_value
from seasonmatcher import season_match
from weigihtedrgbpair import weighted_rgb_pair
from filtersmallclusters import filter_small_clusters

def warmth(rgb):
    r, g, b = rgb
    return restrict_value(((r - b) / 255 + 1) / 2, 0.0, 1.0)

def lightness(rgb):
    r, g, b = rgb
    return restrict_value(((r + g + b) / 3) / 255, 0.0, 1.0)

def chroma(rgb):
    r, g, b = rgb
    return restrict_value((max(r,g,b) - min(r,g,b)) / 255, 0.0, 1.0)


 
def analyze(clusters, chosen_season):
    """Exercise 14. Fake cluster list in, scored result out."""
    kept = filter_small_clusters(clusters)
    colour = weighted_rgb_pair(kept)
 
    w = warmth(colour)
    l = lightness(colour)
    c = chroma(colour)
 
    ranked = season_match(w, l, c)
 
    for season, score, weakest in ranked:
        if season == chosen_season:
            return {
                "colour": colour,
                "match": score * 100,
                "reason": weakest,
                "best_match": ranked[0][0],
            }
 
 
def apply_cast(clusters, r_mult, g_mult, b_mult):
    """Exercise 15 helper. Fake a lighting condition."""
    shifted = []
    for (r, g, b), count in clusters:
        shifted.append((
            (restrict_value(r * r_mult, 0, 255),
             restrict_value(g * g_mult, 0, 255),
             restrict_value(b * b_mult, 0, 255)),
            count
        ))
    return shifted
