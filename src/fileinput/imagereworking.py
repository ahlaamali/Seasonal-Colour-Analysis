
"""

open with Pillow, exif transpose[ImageOps], convert to NumPy array, resize longest side to 512
"""
from PIL import Image, ImageOps
from pathlib import Path
import numpy as np
from src.clustering.filtersmallclusters import filter_small_clusters
from src.imagemodifying.crop import center_crop
from sklearn.cluster import KMeans  # type: ignore[import-untyped]


#reformats images and turns it into an array. saves from having to do steps over and over.
def image_load(file_path):
    img = Image.open(file_path)
    image_reworked = ImageOps.exif_transpose(img).convert("RGB").thumbnail(512,512)
    return np.array(image_reworked)
    

#To turn 300,000 pixels into a handful of colours you can actually score.
def extract_clusters(img, k=4,crop=200):
    pixels = center_crop(img,any).reshape(-1, 3).astype(np.float64) #work out the rows, columns are 3 = channels           
    kmeans = KMeans(n_clusters=k).fit(pixels) #group the pixels into two groups
    counts = np.bincount(kmeans.labels_)
     #kmeans.labels tells you what groups the pixels are in and  bin count is counting how many pixels are in each group

    pairs = list(zip(kmeans.cluster_centers_, counts))
    #zip pairs up two or more lists by position.
    #pairs each colour with its pixel count
    #list cast converts it into a list.
    
    return filter_small_clusters(pairs)   # your function, at the end
 