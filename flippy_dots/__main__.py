import time

import board
import neopixel
import numpy as np

from flippy_dots.write_flipdots import write

FRAME_SIZE_BYTES = 8


def main():
    with neopixel.NeoPixel(board.D18, 2 * 8, bpp=4, auto_write=False) as pixels:
        print("Starting bad apple...")

        while True:
            with open("frames.bin", "rb") as f:
                while frame := f.read(FRAME_SIZE_BYTES):
                    frame_start = time.time()

                    frame = bytes_to_binary_numpy_array(frame)
                    frame = frame.reshape(8, 8)
                    frame = np.rot90(frame)
                    write(pixels, frame)
                    for _ in range(3):
                        pixels.show()

                    frame_duration = time.time() - frame_start
                    time.sleep(1 / 30 - frame_duration)


def bytes_to_binary_numpy_array(
    data: bytes,
) -> np.ndarray[tuple[int], np.dtype[np.bool_]]:
    bits = np.unpackbits(np.frombuffer(data, dtype=np.uint8))
    return bits.astype(np.bool_)


main()
