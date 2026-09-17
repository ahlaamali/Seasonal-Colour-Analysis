from pipelinesimulation import analyze
from pipelinesimulation import apply_cast

"""

tolerance_test
    Takes one garment and scores it three times, once under each
    fake lighting condition, then returns how far apart those
    three scores landed.
    A small spread means the pipeline survives lighting changes.
    A large spread means the same garment reads as different seasons
    depending on the room, which is the thing white balance has to fix.
    

What this is showing:
It tells you whether your app is measuring the garment or the lighting.

Large spread means the lighting is winning. Same sweater, different rooms, different answers. So the app is unreliable. 
A user photographs their coat in the kitchen and gets Autumn, then in the bathroom and gets Spring.

Solutin for this case:
Add gray_world before the scoring. That's the fix the whole day 6 exercise was for.
Re-run and check the spread shrank.
If it's still large, switch to the white paper reference method, which is more accurate than Gray World.
If it's still large, the honest conclusion is that phone photos under uncontrolled 
lighting aren't precise enough for this, and you'd need to tell users to shoot in daylight.
"""
def tolerance_test(clusters, chosen_season):
    conditions = {
        "neutral":     (1.00, 1.00, 1.00),
        "warm bulb":   (1.25, 1.00, 0.78),
        "cool fluoro": (0.82, 1.05, 1.22),
    }
 
    scores = []
    for label, (rm, gm, bm) in conditions.items():
        result = analyze(apply_cast(clusters, rm, gm, bm), chosen_season)
        scores.append(result["match"])
        print(f"{label:<12} {result['match']:.1f}%   best: {result['best_match']}")
 
    return max(scores) - min(scores)
 