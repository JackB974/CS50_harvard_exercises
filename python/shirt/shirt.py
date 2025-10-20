import sys
from PIL import Image, ImageOps
import os

#input = photo of someone / output (new file) = input + shirt
#crop input to fit with output
#input ==> crop shirt==> applie cropped shirt to input == > produce output as same foramt as input which is input + shirt

suffixes = (".jpg", ".jpeg", ".png")
extension1 = os.path.splitext(sys.argv[1])
extension2 = os.path.splitext(sys.argv[2])


if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")
elif extension1[1] != extension2[1]:
    sys.exit("Input and output have different extensions")
elif sys.argv[1].endswith(suffixes) and sys.argv[2].endswith(suffixes):
    shirt = Image.open("shirt.png")
    size_shirt = shirt.size
    before = Image.open(sys.argv[1])
    crop_before = ImageOps.fit(before, size_shirt)
    crop_before.paste(shirt, shirt)
    crop_before.save(sys.argv[2])
else:
    sys.exit("Invalid input")
