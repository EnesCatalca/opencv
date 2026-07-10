import cv2
import numpy as np

img = cv2.imread("images/klon.jpg",0) #0 ile resmi gri tonlamaya çeviriyoruz
row, col = img.shape

M = cv2.getRotationMatrix2D((col/2,row/2),90,1) #resmi döndürmek için gerekli matrisi oluşturuyoruz. sütün sayısı/2 ve satır sayısı/2 resmin merkezini verir. 90 döndürme açısı, 1 ise ölçek faktörüdür.

dst = cv2.warpAffine(img,M,(col,row)) #resmi döndürür
cv2.imshow("Original",img)
cv2.imshow("Rotated",dst)

cv2.waitKey(0)
cv2.destroyAllWindows()