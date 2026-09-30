# Season scoring 
[pipeline simulation] = this file offers a skeleton of pipeline of how my app will work. thus this is a trial before using real pixels from clothing.

warmth = extracts warmth [represents a color's undertone bias] from RGB. Returns a number between 0 and 1.

lightness = extracts lightness[how light or dark colour appears] value from RGB. Returns a number between 0 and 1.

chroma = extracts chroma[intensity of a colour] from RGB. Returns a number between 0 and 1.

apply cast = simulates a lightbulb. Pass it colours and three multipliers, and it shifts every colour as if the light changed. This is used to check clothing score when the lighting changes [warm, cool etc]. <-- Purely for testing

analyze = Pass it a list of colours with pixel counts and a season name.
It filters out the tiny colours[small clusters], blends the rest into one colour [weighted rgb pair], measures that colour on the three axes, scores it against the seasons, and returns how well it matched the season initally passed.


season match [season matcher] =When provided warmth,value, and chroma, this function will find the season best matching it by computing the range score for warmth,value and chroma. Then taking the average of the computed scores and seeing which season it  best aligns with.