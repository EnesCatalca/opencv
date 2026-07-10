import cv2
import numpy as np  
from matplotlib import pyplot as plt


img = cv2.imread("images/klon.jpg",0) #0 ile resmi gri tonlamaya çeviriyoruz griye çevirme sebebimiz eşikleme işlemi yaparken daha kolay işlem yapabilmek içindir

ret,th1 = cv2.threshold(img,127,255,cv2.THRESH_BINARY) #hangi resime uyguladığımız ve eşik değeri 127, eşik değeri 127 den büyük olan pikselleri beyaz yapar, eşik değeri 127 den küçük olan pikselleri siyah yapar

th2 = cv2.adaptiveThreshold(img,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,11,2) #eşik değeri her piksel için farklı olarak hesaplanır. 11 ise komşu piksellerin sayısıdır. 2 ise eşik değerinden çıkarılacak değerdir
th3 = cv2.adaptiveThreshold(img,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY,11,2) #eşik değeri her piksel için farklı olarak hesaplanır. 11 ise komşu piksellerin sayısıdır. 2 ise eşik değerinden çıkarılacak değerdir

cv2.imshow("Original",img)
cv2.imshow("Thresholded",th1)
cv2.imshow("Adaptive Thresholded",th2)
cv2.imshow("Adaptive Thresholded Gaussian",th3)
cv2.waitKey(0)
cv2.destroyAllWindows()