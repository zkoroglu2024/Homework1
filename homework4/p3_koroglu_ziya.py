"""
COP 4045 - Homework 4, Problem 3: Fade to Black and White
Author: Ziya Batur Koroglu

Animates a smooth transition from a color image to its black-and-white
version and back to the original.
"""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation


def image_load(filename):
    return plt.imread(filename)


def convert_bw(img):
    """Return the B/W (grayscale) version of img, shape (h, w, 3), dtype uint8.

    Each pixel [r, g, b] becomes [a, a, a], where a is the average of r, g, b.
    No loops: numpy computes the average over the color axis for all pixels.
    """
    avg = img[:, :, :3].mean(axis=2).astype(np.uint8)   # shape (h, w)
    # repeat the (h, w) average 3 times along the 3rd axis -> shape (h, w, 3)
    return np.dstack((avg, avg, avg))


def image_gen(file, steps=30):
    """Generator for image arrays between the color image and its B/W version."""
    img1 = image_load(file)                  # original color image
    if img1.ndim != 3:
        print("Error: the image must be a color image.", file=sys.stderr)
        exit(2)
    img1 = img1[:, :, :3]                    # drop alpha channel, if any
    img2 = convert_bw(img1)                  # black-and-white version

    # s goes from 0 to 1 (color -> B/W) and back to 0 (B/W -> color)
    svalues = np.hstack([np.linspace(0.0, 1.0, steps), np.linspace(1.0, 0, steps)])

    # build all frames once so we don't have to repeat that later
    images = [np.uint8(img1 * (1.0 - s) + img2 * s) for s in svalues]

    while True:             # repeat all images in a loop
        for img in images:
            yield img


# load the image from the same folder as this .py file
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FILENAME = "florida-keys-800-480.jpg"

fig = plt.figure()
# create the image plot and indicate it is animated. Start with the color image.
im = plt.imshow(image_load(FILENAME), interpolation='none', animated=True)

imggen = image_gen(FILENAME, steps=30)


# updatefig is called for each frame, each update interval
def updatefig(*args):
    img_array = next(imggen)      # get next image animation frame
    im.set_array(img_array)       # set it. FuncAnimation will display it
    return (im,)


# create the animation object that calls updatefig every 60 ms
ani = animation.FuncAnimation(fig, updatefig, interval=60, blit=False,
                              cache_frame_data=False)
plt.title("Color to B/W transition")
plt.axis("off")
plt.show()
