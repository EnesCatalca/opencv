import cv2
import numpy as np

img = cv2.imread("images/h_line.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray, 75, 150)# ilk parametre resmin ikinci parametre düşük eşik değeri, üçüncü parametre yüksek eşik değeri
lines = cv2.HoughLinesP(edges, 1, np.pi/180, 50, minLineLength=50, maxLineGap=200)#ilk parametre kenarların bulunduğu resim, ikinci parametre rho, üçüncü parametre theta, dördüncü parametre eşik değeri, beşinci parametre minimum çizgi uzunluğu, altıncı parametre maksimum çizgi boşluğu    
print(lines)
for line in lines:
    x1, y1, x2, y2 = line[0]
    cv2.line(img, (x1, y1), (x2, y2), (0, 255, 0), 2)

cv2.imshow("Hough Lines", img)
cv2.imshow("Edges", edges)
cv2.imshow("Gray", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()