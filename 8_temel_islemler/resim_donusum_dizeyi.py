import cv2
import numpy as np

img = cv2.imread("images/klon.jpg",0) #0 ile resmi gri tonlamaya çeviriyoruz
row, col = img.shape

M = np.float32([[1,0,10],[0,1,70]]) #resmi sağa 10 ve aşağı 70 kaydırır

dst = cv2.warpAffine(img,M,(col,row)) #resmi kaydırır

cv2.imshow("Original",img)
cv2.imshow("Shifted",dst)
cv2.waitKey(0)
cv2.closeAllWindows()