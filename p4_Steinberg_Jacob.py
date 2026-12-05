# p4_Steinberg_Jacob.py
# Jacob Steinberg
# COP 4045 - Homework 4 - Problem 4: Miniature Effect

from pathlib import Path
import sys

import numpy as np

from image_blur import image_load, image_save, img_blur


def img_miniature(
    img: np.ndarray,
    levels: tuple[int, ...] = (31, 15, 0, 7, 21),
) -> np.ndarray:
    if img.ndim != 3 or img.shape[2] != 3 or img.dtype != np.uint8:
        raise ValueError('Use an RGB uint8 image.')

    height = img.shape[0]
    if not 3 <= len(levels) <= height or len(set(levels)) < 3:
        raise ValueError('Use at least three slices and three blur levels.')
    if any(size< 0 or (size != 0 and size % 2 == 0) for size in levels):
        raise ValueError('Use zero or positive odd blur grid sizes.')

    result = img.copy()
    for i, size in enumerate(levels):
        start = i * height // len(levels)
        end = (i + 1) * height // len(levels)
        if size <= 1:
            continue

        radius = size // 2
        padded = np.pad(img, ((radius, radius), (radius, radius),
                              (0, 0)), mode='edge')
        strip = padded[start:end + 2 * radius]
        weights = np.ones((size, size))
        blurred = img_blur(strip, weights)
        result[start:end] = blurred[radius:-radius, radius:-radius]

    return result


def main() -> None:
    if len(sys.argv) > 1:
        filename = Path(sys.argv[1])
    else:
        filename = Path(__file__).with_name('motorcycle.png')

    output = filename.with_name(f'{filename.stem}-miniature.png')
    img = image_load(str(filename))
    if np.issubdtype(img.dtype, np.floating):
        img = np.rint(img * 255).astype(np.uint8)
    if img.ndim == 2:
        img = np.repeat(img[:, :, np.newaxis], 3, axis=2)
    elif img.shape[2] == 4:
        img = img[:, :, :3]
    result = img_miniature(img)
    image_save(str(output), result)
    print(f'Miniature image saved to {output.name}')


if __name__ == '__main__':
    main()
