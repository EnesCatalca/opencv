import cv2
import numpy as np

img  = cv2.imread("images/map.jpg")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.blur(gray, (3,3))
ret, thresh = cv2.threshold(blur, 30, 255, cv2.THRESH_BINARY)
#hull dediğimiz şey, bir şeklin konveks (dışbükey) bir versiyonudur. Konveks hull, bir şeklin tüm noktalarını içeren en küçük konveks şekildir. 
contours,hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
hull=[]
for i in range(len(contours)):
    hull.append(cv2.convexHull(contours[i], False)) #burada yapılan işlemi konturların konveks hull'ünü bulmak için yapıyoruz. ikinci parametre ise konveks hull'ün noktalarının sıralanıp sıralanmayacağını belirler. False ise sıralama yapılmaz.

bg = np.zeros((thresh.shape[0], thresh.shape[1], 3),np.uint8)

for i in range(len(contours)):
    cv2.drawContours(bg, contours, i, (255,0,0), 3,8) #konturları mavi renkte çiziyoruz
    cv2.drawContours(bg, hull, i, (0,255,0), 2,8) #1. parametre: çizilecek görüntü, 2. parametre: çizilecek konturlar, 3. parametre: çizilecek konturun indexi, 4. parametre: renk, 5. parametre: kalınlık, 6. parametre: çizgi tipi

cv2.imshow("original", img)
cv2.imshow("Image with contours and convex hull", bg)


#cv2.imshow("original", img)
#cv2.imshow("gray", gray)
#cv2.imshow("blur", blur)
#cv2.imshow("thresh", thresh)

cv2.waitKey(0)
cv2.destroyAllWindows()