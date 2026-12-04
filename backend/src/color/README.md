# Color math primitives
clamp = to restrict a value to either a ceiling or floor to make it stay inside a usable range

rgb to lab [color extraction] = a lab conversion , which takes rgb  from the image and converts it into lab for each color where lab is :
L  --> lightness, 0 to 100
a  -->  green to red axis, roughly -128 to 127
b  -->  blue to yellow axis, roughly -128 to 127


L* = lightness

a* = green ↔ red
negative = green
positive = red

a* < 0 → more green
a* = 0 → neither green nor red
a* > 0 → more red

b* = blue ↔ yellow
negative = blue
positive = yellow

Negative b* → cooler/bluer
Positive b* → warmer/yellower


[dominant colour]

colour count  = counts how often each colour appears and returns the most frequent one as an (r, g, b) tuple, wil be used directly

pixel to percent = takes the amount of pixels of each colour present and converts it to percentages, so when i need to deduce the colour i can scrap it based on some arbitrary threshold [maybe 5%]