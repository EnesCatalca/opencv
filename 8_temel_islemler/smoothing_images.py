import cv2
import numpy as np

img_filter = cv2.imread("images/filter.png")
img_median = cv2.imread("images/median.png")
img_bilateral = cv2.imread("images/bilateral.png")

blur = cv2.blur(img_filter, (5,5)) #ortalama bulanıklaştırma kernel boyutu (11,11)
blur2 = cv2.GaussianBlur(img_filter, (5,5), cv2.BORDER_DEFAULT) #gaussian bulanıklaştırma kernel boyutu (5,5)
blur_m = cv2.medianBlur(img_median, 9) #medyan bulanıklaştırma kernel boyutu 9
blur_b = cv2.bilateralFilter(img_bilateral, 9, 75, 75) #bilateral bulanıklaştırma kernel boyutu 9, sigmaColor 75, sigmaSpace 75

cv2.imshow("Original", img_filter)
cv2.imshow("Blur", blur)
cv2.imshow("Gaussian Blur", blur2)
cv2.imshow("Original Median", img_median)
cv2.imshow("Median Blur", blur_m)

cv2.imshow("Original Bilateral", img_bilateral)
cv2.imshow("Bilateral Blur", blur_b)

cv2.waitKey(0)
cv2.destroyAllWindows()