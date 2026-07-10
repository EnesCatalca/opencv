import cv2
import numpy as np
#contours: bir nesnenin sınırlarını tanımlayan eğrilerdir. Konturlar, nesnelerin şekillerini tanımlamak ve analiz etmek için kullanılır. OpenCV'de konturlar, genellikle ikili görüntülerde (binary images) bulunur ve bu görüntülerde nesneler beyaz (255) ve arka plan siyah (0) olarak temsil edilir.
img = cv2.imread("images/contour1.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

ret, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY) #ret: eşik değeri, thresh: eşiklenmiş görüntü, 127: eşik değeri, 255: maksimum değer, cv2.THRESH_BINARY: eşikleme türü (binary thresholding)

contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)#contours: bulunan konturların listesi, hierarchy: konturların hiyerarşik yapısı, thresh: girdi görüntüsü, cv2.RETR_TREE: kontur alma yöntemi (hiyerarşik), cv2.CHAIN_APPROX_SIMPLE: kontur noktalarını sıkıştırma yöntemi (sadece köşe noktalarını saklar)

cv2.drawContours(img, contours, -1, (0, 0, 255), 3) # contours: çizilecek konturlar, -1: tüm konturlar, (0, 0, 255): kırmızı renk, 3: çizgi kalınlığı

cv2.imshow("thresh", thresh)
cv2.imshow("contours", img)
cv2.waitKey(0)  
cv2.destroyAllWindows()
