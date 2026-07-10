import cv2
import numpy as np 

img = cv2.imread("images/klon.jpg")
dimensions = img.shape
print(dimensions)

color = img[420, 500]
print("BGR: ", color)

blue = img[420, 500, 0]
print("blue: ",blue)

green = img[420, 500, 1]
print("green: ",green)

red = img[420, 500, 2]
print("red: ",red)

img[420, 500, 0] = 250
print("Yeni blue: ", img[420, 500, 0])

blue1 = img.item(150,200,0) #item() fonksiyonu ile de aynı işlemi yapabiliriz
print("blue1: ", blue1)

img.itemset((150,200,0), 172) #itemset() fonksiyonu ile 150 200 de ki mavi değerini 172 yapalım
print("Yeni blue1: ", img.item(150,200,0))








cv2.imshow("Klon Asker", img)
cv2.waitKey(0)
cv2.destroyAllWindows()