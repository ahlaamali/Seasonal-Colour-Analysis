from src.clustering.filtersmallclusters import filter_small_clusters
from src.imagemodifying.crop import center_crop
from sklearn.cluster import KMeans  # type: ignore[import-untyped]
import numpy as np



#To turn 300,000 pixels into a handful of colours you can actually score.
def extract_clusters(img, k=4,crop=200):
    pixels = center_crop(img,crop).reshape(-1, 3).astype(np.float64) #work out the rows, columns are 3 = channels           
    kmeans = KMeans(n_clusters=k).fit(pixels) #group the pixels into two groups
    counts = np.bincount(kmeans.labels_)
     #kmeans.labels tells you what groups the pixels are in and  bin count is counting how many pixels are in each group

    pairs = list(zip(kmeans.cluster_centers_, counts))
    #zip pairs up two or more lists by position.
    #pairs each colour with its pixel count
    #list cast converts it into a list.
    
    return filter_small_clusters(pairs)   # your function, at the end
 