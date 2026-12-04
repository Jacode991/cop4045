# p3_Steinberg_Jacob.py
# Jacob Steinberg
# COP 4045 - Homework 4 - Problem 3: Fade to Black and White


from collections.abc import Iterator
from pathlib import Path
import sys

import matplotlib.animation as animation
from matplotlib.image import AxesImage
import matplotlib.pyplot as plt
import numpy as np


def image_load(filename: str) -> np.ndarray:
    return plt.imread(filename)


def convert_bw(img: np.ndarray) -> np.ndarray:
    average = np.mean(img, axis=2).astype(np.uint8)
    return np.broadcast_to(average[:, :, np.newaxis], img.shape).copy()


def image_gen(filename: str, steps: int = 30) -> Iterator[np.ndarray]:
    
    if steps < 2:
        raise ValueError('At least two steps are required.')

    img1 = image_load(filename)
    img2 = convert_bw(img1)

    # Move from color to grayscale, then back to color.
    svalues = np.hstack([np.linspace(0.0, 1.0, steps),
                         np.linspace(1.0, 0.0, steps)])
    images = [np.uint8(img1 * (1.0 - s) + img2 * s) for s in svalues]

    while True:
        for img in images:
            yield img


def main() -> None:
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        filename = str(Path(__file__).with_name('florida-keys-800-480.jpg'))

    fig = plt.figure()
    im = plt.imshow(image_load(filename), interpolation='none', animated=True)
    imggen = image_gen(filename, steps=30)

    def updatefig(*args: object) -> tuple[AxesImage, ...]:
        im.set_array(next(imggen))
        return (im,)

    ani = animation.FuncAnimation(
        fig, updatefig, interval=60, blit=False, cache_frame_data=False
    )
    plt.title('Color to Black and White and Back')
    plt.axis('off')
    plt.show()


if __name__ == '__main__':
    main()
