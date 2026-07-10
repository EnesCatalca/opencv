import cv2 
import numpy as np

img1 = cv2.imread("images/coins.jpg")
img2 = cv2.imread("images/balls.jpg")

gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)  

img1_blur = cv2.medianBlur(gray1, 5)#ikinci parametre ne kadar büyük olursa o kadar fazla bulanıklaşır. 5 iyi bir değerdir. tek ve pozitif bir sayı olmalıd
img2_blur = cv2.medianBlur(gray2, 5)

circles = cv2.HoughCircles(img1_blur, cv2.HOUGH_GRADIENT, 1, img1.shape[0]/4, param1=200, param2=10, minRadius=30, maxRadius=89)#1. parametre: girdi görüntüsü, 2. parametre: kullanılan yöntem, 3. parametre: çözünürlük, 4. parametre: minDist, 5. parametre: param1, 6. parametre: param2, 7. parametre: minRadius, 8. parametre: maxRadius
circles2 = cv2.HoughCircles(img2_blur, cv2.HOUGH_GRADIENT, 1, img2.shape[0]/10, param1=200, param2=10, minRadius=20, maxRadius=50)    

if circles2 is not None:
    circles2 = np.uint16(np.around(circles2))
    for i in circles2[0, :]:
        cv2.circle(img2, (i[0], i[1]), i[2], (0, 255, 0), 2),

if circles is not None:
    circles = np.uint16(np.around(circles))
    for i in circles[0, :]:
        cv2.circle(img1, (i[0], i[1]), i[2], (0, 255, 0), 2)


cv2.imshow("Circles Detected in Coins", img1)
cv2.imshow("Circles Detected in Balls", img2)
cv2.waitKey(0)
cv2.destroyAllWindows()