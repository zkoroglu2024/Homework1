"""
COP 4045 - Homework 4, Problem 4: Miniature Effect
Author: Ziya Batur Koroglu

Uses image_load, image_save and img_blur from image_blur.py (posted on Canvas).
"""
import os

import numpy as np

from image_blur import image_load, image_save, img_blur


def img_miniature(img, focus=0.65, nslices=12, blur_step=4):
    """Return a copy of img with the miniature (tilt-shift) effect.

    img       - image ndarray from image_load()
    focus     - where the sharp area is, as a fraction of the height
                (0.0 = top, 1.0 = bottom)
    nslices   - number of horizontal slices (at least 3)
    blur_step - how much the blur grid grows for each slice away from focus

    The slice at the focus row is not blurred. Each slice further away
    gets a bigger blurring grid: 1 + 2*blur_step*d, where d is the
    distance (in slices) from the focus slice.
    """
    if nslices < 3:
        raise ValueError("need at least 3 slices")

    # img_blur works with uint8 pixels; PNG files load as floats 0..1
    if img.dtype != np.uint8:
        img = (img * 255).astype(np.uint8)
    img = img[:, :, :3]

    h = img.shape[0]
    bounds = np.linspace(0, h, nslices + 1).astype(int)   # slice row limits
    focus_slice = min(int(focus * nslices), nslices - 1)

    result = img.copy()
    blurred = {}          # cache: grid size -> blurred image (blur each size once)
    for i in range(nslices):
        dist = abs(i - focus_slice)
        if dist == 0:
            continue                      # the focus slice stays sharp
        size = 1 + 2 * blur_step * dist   # odd grid size: 9, 17, 25, ...
        if size not in blurred:
            blurred[size] = img_blur(img, np.ones((size, size)))
        r0, r1 = bounds[i], bounds[i + 1]
        result[r0:r1] = blurred[size][r0:r1]
    return result


def main():
    # work in the same folder as this .py file (images are there)
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    filename = "Grand_Teton-800-480.jpg"
    img = image_load(filename)
    mini = img_miniature(img, focus=0.65, nslices=12, blur_step=3)
    image_save("Grand_Teton-800-480_miniature.png", mini)
    print("Saved the miniature version of {} to {}".format(
        filename, "Grand_Teton-800-480_miniature.png"))


if __name__ == "__main__":
    main()
