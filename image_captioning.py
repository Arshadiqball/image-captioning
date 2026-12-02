"""Caption an image by its dominant color."""
from __future__ import annotations

def caption(pixels: list[tuple[int, int, int]]) -> str:
    if not pixels:
        raise ValueError("pixels required")
    totals = [0, 0, 0]
    for pixel in pixels:
        if len(pixel) != 3 or any(channel < 0 or channel > 255 for channel in pixel):
            raise ValueError("rgb pixel required")
        for index, channel in enumerate(pixel):
            totals[index] += channel
    best = max(totals)
    if totals.count(best) > 1:
        return "A mixed-color image."
    name = ("red", "green", "blue")[totals.index(best)]
    return f"A mostly {name} image."

def main() -> None:
    print(caption([(200, 10, 10)]))

if __name__ == "__main__":
    main()
