from src.imagemodifying.image_calculations import center_crop
from sklearn.cluster import KMeans  
import numpy as np 



def extract_clusters(img, k=4,crop=200):
    pixels = center_crop(img,crop).reshape(-1, 3).astype(np.float64) #work out the rows, columns are 3 = channels           
    kmeans = KMeans(n_clusters=k).fit(pixels) #group the pixels into two groups
    counts = np.bincount(kmeans.labels_)

    pairs = list(zip(kmeans.cluster_centers_, counts))
        
    return filter_small_clusters(pairs)   # your function, at the end
 
 


def filter_small_clusters(pairs, threshold=5.0):
    total = sum(count for rgb, count in pairs)

    kept = []
    for rgb, count in pairs:
        percent = (count / total) * 100
        if percent >= threshold:
            kept.append((rgb, count))

    return kept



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


        







