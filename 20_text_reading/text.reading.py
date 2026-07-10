from PIL import Image
import pytesseract

img = Image.open(r"20_text_reading\text.png")
text = pytesseract.image_to_string(img, lang="eng")
print(text)