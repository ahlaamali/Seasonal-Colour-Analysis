"""
[ ] Center crop to a fixed box for now, real segmentation comes Day 15
[ ] Reshape pixels to (N, 3) and cast to float
[ ] from sklearn.cluster import KMeans, run with n_clusters=4
[ ] Count pixels per cluster, sort by size, discard anything under 5 percent
[ ] Convert surviving centers with skimage.color.rgb2lab. It expects 0 to 1, not 0 to 255. This trips up almost everyone once.
[ ] Print the Lab values


"""
from PIL import Image
from pathlib import Path
import numpy as np
from sklearn.cluster import KMeans


grey = np.array(Image.open("data/raw/grey_warm.jpeg"))
print(grey.mean(axis=(0,1)))