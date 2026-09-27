"""
Input is Image where it  = Height[Columns], Width[Rows], Channels [R,G,B]
First convert it to the float64
Then get the channels, mean(axis=(0,1))

Then compute the average of the channels, broadcasting

Next compute scale factors

Apply scaling then return the newly balanced image as type float64

**The arithmetic gives float64, so this can't be saved or displayed without another conversion.
Thus convert it back is uint8 and clip it --> return

"""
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


"""
Practice array, deliberately warm
"""

warm = np.full((50, 50, 3), 0, dtype=np.uint8)
warm[:, :, 0] = 180    # red
warm[:, :, 1] = 130    # green
warm[:, :, 2] = 90     # blue

original = Image.fromarray(warm)
original = original.resize((200,200), Image.Resampling.NEAREST)
#original.show()


img = grey_world(warm)
img = Image.fromarray(img)
final = img.resize((200,200), Image.Resampling.NEAREST)
#final.show()


#print(grey_world(warm))


def max_rgb(img, percentile=100):
    """
    Assume the brightest pixel is white.
    Survives a single colour filling the frame, because highlights are
    still near white. Set percentile below 100 to ignore glare and
    blown out pixels.
    """
    assert img.shape[2] == 3
    img_f = img.astype(np.float64)

    flat = img_f.reshape(-1, 3)
    if percentile >= 100:
        brightest = flat.max(axis=0)
    else:
        brightest = np.percentile(flat, percentile, axis=0)

    scale = brightest.max() / brightest

    return np.clip(img_f * scale, 0, 255).astype(np.uint8)