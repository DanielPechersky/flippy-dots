import neopixel
import numpy as np


def write(
    pixels: neopixel.NeoPixel, frame: np.ndarray[tuple[int, int], np.dtype[np.bool_]]
):
    assert frame.shape == (8, 8), f"Frame shape should be (8, 8) but is {frame.shape}"
    assert len(pixels) == 2 * 8, (
        f"Pixels must be exactly 16 pixels long but is {len(pixels)} pixels long"
    )

    # replace with np.flipud ?
    frame = np.fliplr(np.flip(frame))
    frame = frame.reshape(-1, 4).astype(np.uint8)
    frame = frame[:, (1, 0, 2, 3)]

    for i in range(len(pixels)):
        pixels[i] = (frame[i, :] * 255).tolist()


def print_frame(frame: np.ndarray[tuple[int, int], np.dtype[np.bool_]]):
    for row in frame:
        print("".join(["□" if pixel else "■" for pixel in row]))
