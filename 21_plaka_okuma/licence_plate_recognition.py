import cv2
import numpy as np
import pytesseract  
import imutils

img = cv2.imread('21_plaka_okuma\\licence_plate.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
filtered = cv2.bilateralFilter(gray, 6, 250, 250)#gürültüyü azaltır ayrıntıları azaltarak kenarları daha belirgin hale getirir
edged = cv2.Canny(filtered, 30, 200)#kenarları bul




contours = cv2.findContours(edged, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)#konturları bul
cnts = imutils.grab_contours(contours)# countoursdaki uygun konturu bul
cnts = sorted(cnts, key=cv2.contourArea, reverse=True)[:10]#0dan 10a kadar olan değerler için kordinatları alana göre tersten sırala 10 a kadar olmasının sebebi ise plaka dışında büyük alanlara sahip konturların da bulunmasıdır
screen = None


for c in cnts:
    epsilon = 0.018 * cv2.arcLength(c, True)#konturun çevresini hesapla
    approx = cv2.approxPolyDP(c, epsilon, True)#konturu yaklaştırır
    if len(approx) == 4:#eğer köşe sayısı 4 ise bu konturu plaka olarak kabul et
        screen = approx#bu konturu plaka olarak kabul et
        break


mask = np.zeros(gray.shape, np.uint8)#siyah bir maske oluştur
new_image = cv2.drawContours(mask, [screen], 0, (255,255,255), -1)#maskeye plaka konturunu çiz
new_image = cv2.bitwise_and(img, img, mask=mask)#orjinal resimle maske arasında bitwise and işlemi yaparak sadece plaka kısmını al



(x, y) = np.where(mask == 255)#maskede beyaz olan yerlerin koordinatlarını al
(topx, topy) = (np.min(x), np.min(y))#koordinatların minimum değerlerini al sol üst köşe
(bottomx, bottomy) = (np.max(x), np.max(y))#koordinatların maksimum değerlerini al sağ alt köşe
cropped = gray[topx:bottomx+1, topy:bottomy+1]#plaka kısmını kırp


text = pytesseract.image_to_string(cropped, lang='eng')#kırpılan plaka kısmından metin çıkar
print("Plaka:", text)#çıkarılan metni yazdır
cv2.imshow('Original Image', img)
cv2.imshow('Mask', mask)
cv2.imshow('Cropped', cropped)
cv2.imshow('Plaka', new_image)
cv2.waitKey(0)
cv2.destroyAllWindows()