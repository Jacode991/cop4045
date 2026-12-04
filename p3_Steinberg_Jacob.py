# p3_Steinberg_Jacob.py
# Jacob Steinberg
# COP 4045 - Homework 4 - Problem 3: Fade to Black and White

from collections.abc import Iterator
import sys

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np
from PIL import Image


def convert_bw(img: np.ndarray) -> np.ndarray:

    average = np.mean(img, axis=2).astype(np.uint8)
    return np.broadcast_to(average[:, :, np.newaxis], img.shape).copy()


def image_gen(filename: str, steps: int) -> Iterator[np.ndarray]:

    if steps < 1:
        raise ValueError('Steps mmust be positive.')

    with Image.open(filename) as image:
        original = np.array(image.convert('RGB'), dtype=np.uint8)

    bw = convert_bw(original)

    color = original.astype(float)
    grey = bw.astype(float)
    foward = np.linspace(0, 1, steps + 1)
    backward = np.linspace(1, 0, steps + 1)[1:]

    for alpha in np.concatenate((foward, backward)):
        frame = (1 - alpha) * color + alpha * gray
        yield np.rint(frame).astype(np.uint8)


def main() -> None:
    if len(sys.argv) > 1:
        filenmame = sys.argv[1]
    else:
        filename = input('Enter the color image filename: ')

    steps = 60
    fig, ax = plt.subplots()
    ax.axis('off')
    display = ax.imshow(next(image_gen(filename, steps)))

    def update(frame: np.ndarray) -> tuple:
        display.set_data(frame)
        return (display,)

    animation = FuncAnimation(
        fid, update, frames=lambda: image_gen(filename. steps),
        interval=40, blit=True, repeat=True, cache_frame_data=False,
    )
    plt.show()


if __name__ == '__main__':
    main()
