import cv2

img = cv2.imread('images/contour.png')

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_,thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
M = cv2.moments(thresh)


X = int(M['m10']/M['m00'])
Y = int(M['m01']/M['m00'])

cv2.circle(img, (X,Y), 3, (0,0,255), -1)

cv2.imshow('Original Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()