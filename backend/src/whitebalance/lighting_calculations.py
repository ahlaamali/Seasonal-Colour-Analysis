
import numpy as np
from PIL import Image
def grey_world(img):
    assert img.shape[2] == 3
    img = img.astype(np.float64)
    means = img.mean(axis=(0,1))
    target = means.mean()
    scale = target/means
    
    balanced_image = img * scale
    return np.clip(balanced_image,0,255).astype(np.uint8)




def max_rgb(img, percentile=100):
    assert img.shape[2] == 3
    img_f = img.astype(np.float64)

    flat = img_f.reshape(-1, 3)
    if percentile >= 100:
        brightest = flat.max(axis=0)
    else:
        brightest = np.percentile(flat, percentile, axis=0)

    scale = brightest.max() / brightest

    return np.clip(img_f * scale, 0, 255).astype(np.uint8)