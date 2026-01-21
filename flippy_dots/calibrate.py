import time

import board
import neopixel

SLEEP_DURATION = 1 / 2


def main():
    with neopixel.NeoPixel(board.D18, 2 * 8, bpp=4) as pixels:
        print("Starting calibration...")

        while True:
            for i in range(0, len(pixels)):
                pixels.fill((255, 255, 255, 255))
                pixels[i] = 255, 0, 255, 255
                time.sleep(SLEEP_DURATION)
                pixels.fill((255, 255, 255, 255))
                pixels[i] = 0, 255, 255, 255
                time.sleep(SLEEP_DURATION)
                pixels.fill((255, 255, 255, 255))
                pixels[i] = 255, 255, 0, 255
                time.sleep(SLEEP_DURATION)
                pixels.fill((255, 255, 255, 255))
                pixels[i] = 255, 255, 255, 0
                time.sleep(SLEEP_DURATION)


if __name__ == "__main__":
    main()
