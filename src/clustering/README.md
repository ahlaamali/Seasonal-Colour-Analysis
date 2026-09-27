# Clustering support — filtering small clusters, weighted color averaging
extract clusters =  turn 300,000 pixels into a handful of colours I can actually score.

filter small clusters = drops anything under 5 percent. I.e A white label on a navy sweater is 200 pixels out of 5,200, so it is filtered from the whole.

weighted rgb pair = averages R G B channels and returns it as an averaged tuple. I need a single
number to score across a season so we average the three channels and weigh it against a palettes from seasons. Thus, many colours in and one colour out, sized by how much of the garment each one covers. Then that single colour goes into the warmth, lightness, and chroma functions, and from there into season_match.

