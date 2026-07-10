import cv2
import numpy as np

img1 = cv2.imread("images/aircraft.jpg")
img1 = cv2.resize(img1, (640, 550))

img2 = cv2.imread("images/aircraft1.jpg")
img2 = cv2.resize(img2, (640, 550))

img3 = cv2.imread("images/aircraft.jpg")
img3 = cv2.resize(img3, (640, 550))
img3 = cv2.medianBlur(img3, 7) 
if img1.shape == img2.shape:
    print("same size and channels")
else:
    print("different size and channels")



diff = cv2.subtract(img1, img3)#iki resim arasındaki farkı verir. Farklı olan pikselleri gösterir. Aynı olan pikselleri siyah yapar.
b, g, r = cv2.split(diff)

if cv2.countNonZero(b) == 0 and cv2.countNonZero(g) == 0 and cv2.countNonZero(r) == 0: #b, g, r kanallarında sıfır olmayan piksel sayısı sıfır ise, yani tüm pikseller aynı ise, resimler aynı demektir.
    print("the images are the same")
else:
    print("the images are different")

cv2.imshow("original", img1)
cv2.imshow("blurred", img3)
cv2.imshow("difference", diff)
cv2.waitKey(0)
cv2.destroyAllWindows()