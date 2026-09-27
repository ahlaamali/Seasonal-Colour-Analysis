"""

Step 1: get the total count.
Loop the list, add up all the counts. Here that's 4500.

You need this before you can divide, so it's the first pass.

Step 2: build three running totals.
Start red_total, green_total, blue_total all at 0.

Step 3: loop again, accumulating.
For each item, unpack it into the colour and the count. Then unpack the colour into r, g, b.

Multiply each channel by the count and add to its running total.

First item: r is 20, count is 4200, so red_total becomes 84,000.
Second item: r is 240, count is 300, so red_total becomes 156,000.

Same for green and blue.

Step 4: divide each total by the count total.
156,000 / 4500 = 34.7 for red. Repeat for the other two.


Step 5: return them as a tuple.

Input =
A list. Each item is a tuple holding an RGB tuple and a pixel count.


Output = 
One RGB tuple of floats.

"""

def weighted_rgb_pair(rgb_list):
    sum=0
    red_total=0
    green_total=0
    blue_total=0
    result=()
    if(rgb_list ==[]):
        raise Exception("Error, list is empty.")
        
    for (r,g,b),count in rgb_list:
        sum+=count
        red_total +=count*r
        green_total+=count*g
        blue_total +=count*b
        result=(round((red_total/sum),1),round((green_total/sum),1),round((blue_total/sum),1))
    return result


#print(weighted_rgb_pair([((10,20,30), 99), ((200,100,50), 1)]))
        







