
"""
To do list:
ORGANIZE PROJECT STRUCTURE 
    --> Optimize agenetic results and scoring
    --> Update README and documentation
    --> Add more tests and test images
"""
SEASONS =  {
    "Spring": {
        "Light Spring":  {"warmth": (0.60, 0.85), "value": (0.75, 1.00), "chroma": (0.40, 0.70)},
        "True Spring":   {"warmth": (0.65, 0.90), "value": (0.50, 0.80), "chroma": (0.60, 0.85)},
        "Bright Spring": {"warmth": (0.55, 0.80), "value": (0.50, 0.85), "chroma": (0.80, 1.00)},
        "Warm Spring":   {"warmth": (0.85, 1.00), "value": (0.50, 0.80), "chroma": (0.55, 0.85)},
    },
    "Summer": {
        "Light Summer": {"warmth": (0.20, 0.45), "value": (0.75, 1.00), "chroma": (0.20, 0.50)},
        "True Summer":  {"warmth": (0.10, 0.40), "value": (0.50, 0.80), "chroma": (0.20, 0.50)},
        "Soft Summer":  {"warmth": (0.30, 0.55), "value": (0.40, 0.70), "chroma": (0.00, 0.30)},
        "Deep Summer":  {"warmth": (0.20, 0.45), "value": (0.30, 0.55), "chroma": (0.20, 0.50)},
    },
    "Autumn": {
        "Soft Autumn": {"warmth": (0.50, 0.75), "value": (0.40, 0.70), "chroma": (0.00, 0.30)},
        "True Autumn": {"warmth": (0.70, 0.95), "value": (0.30, 0.60), "chroma": (0.40, 0.70)},
        "Deep Autumn": {"warmth": (0.60, 0.85), "value": (0.00, 0.35), "chroma": (0.40, 0.70)},
        "Warm Autumn": {"warmth": (0.85, 1.00), "value": (0.35, 0.65), "chroma": (0.40, 0.70)},
    },
    "Winter": {
        "True Winter":   {"warmth": (0.00, 0.30), "value": (0.00, 0.50), "chroma": (0.70, 1.00)},
        "Cool Winter":   {"warmth": (0.00, 0.20), "value": (0.40, 0.70), "chroma": (0.60, 0.85)},
        "Bright Winter": {"warmth": (0.20, 0.50), "value": (0.40, 0.70), "chroma": (0.85, 1.00)},
        "Deep Winter":   {"warmth": (0.20, 0.45), "value": (0.00, 0.30), "chroma": (0.60, 0.90)},
    },
}

def subseason_names():
    return {family: list(subs) for family, subs in SEASONS.items()}


def get_ranges(season, subseason):
    return SEASONS[season][subseason]
