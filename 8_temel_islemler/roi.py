#roi -> region of interest
import cv2

img = cv2.imread("images/klon.jpg")
#print(img.shape[:2]) #resmin boyutunu verir

roi = img[30:200, 200:400] #resmin 30-200 satırları ve 200-400 sütunları arasındaki kısmı alır


cv2.imshow("klon", img)
cv2.imshow("roi", roi)

cv2.waitKey(0)
cv2.destroyAllWindows()