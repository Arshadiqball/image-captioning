# Image Captioning

Caption an image from its pixels. The caption names the dominant red, green, or blue channel.

People look this up as `image captioning github` when they want source code they can run, read, and change.

## Features

- The grid must be rectangular.
- The dominant channel becomes the color word.
- A tie is reported as mixed.
- An empty image is rejected.

## Quick start

```bash
python image_captioning.py
python test_image_captioning.py
```

## Example

```python
from image_captioning import caption
print(caption([(200, 10, 10), (180, 0, 0)]))
```

## How it fits together

caption() reads RGB tuples. A vision-language model can replace it when you want richer text.

## Limits

The caption is grounded in the pixel counts, so you can check it.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
