from pipelinesimulation import analyze
from pipelinesimulation import apply_cast

def tolerance_test(clusters, chosen_season):
    """Exercise 15. Same garment, three lightings. Returns the spread."""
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
 