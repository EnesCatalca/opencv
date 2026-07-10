import cv2
import numpy as np

img = cv2.imread("images/text.png")
img1 = cv2.imread("images/contour.png")

gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY) #resmi gri tonlamaya çeviriyoruz
gray1 = cv2.cvtColor(img1,cv2.COLOR_BGR2GRAY) #resmi gri tonlamaya çeviriyoruz

gray1 = np.float32(gray1) #resmi float32 formatına çeviriyoruz çünkü köşe tespiti algoritması bu formatta çalışır
gray = np.float32(gray) #resmi float32 formatına çeviriyoruz çünkü köşe tespiti algoritması bu formatta çalışır
corners = cv2.goodFeaturesToTrack(gray,100,0.01,10) #resimdeki köşeleri bulur. 50 köşe sayısı, 0.01 köşe kalitesi seviyesi, 10 ise köşe noktaları arasındaki minimum uzaklıktır.
corners1 = cv2.goodFeaturesToTrack(gray1,100,0.01,10) #resimdeki köşeleri bulur. 50 köşe sayısı, 0.01 köşe kalitesi seviyesi, 10 ise köşe noktaları arasındaki minimum uzaklıktır.
corners = corners.astype(np.int32) #köşe noktalarını integer formatına çeviriyoruz
corners1 = corners1.astype(np.int32) #köşe noktalarını integer formatına çeviriyoruz
for corner in corners:
    x,y = corner.ravel() #köşe noktasının x ve y koordinatlarını alıyoruz
    cv2.circle(img,(x,y),3,(0,0,255),-1) #köşe noktasına bir daire çiziyoruz. (x,y) köşe noktasının koordinatları, 3 dairenin yarıçapı, 255 dairenin rengi, -1 ise dairenin dolu olduğunu belirtir.

for corner in corners1:
    x,y = corner.ravel() #köşe noktasının x ve y koordinatlarını alıyoruz
    cv2.circle(img1,(x,y),3,(0,0,255),-1) #köşe noktasına bir daire çiziyoruz. (x,y) köşe noktasının koordinatları, 3 dairenin yarıçapı, 255 dairenin rengi, -1 ise dairenin dolu olduğunu belirtir.

cv2.imshow("Corners",img)
cv2.imshow("Corners1",img1)
cv2.waitKey(0)
cv2.destroyAllWindows()