import cv2
import numpy as np

img= cv2.imread("images/starwars.jpg")
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) #resmi griye çevirir. Template matching yaparken genellikle gri resim kullanılır.

template = cv2.imread("images/starwars2.jpg")
template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)
result = cv2.matchTemplate(gray_img, template_gray, cv2.TM_CCOEFF_NORMED) #template matching yapar. Sonuç olarak bir matris döner. Bu matrisin her pikseli, template'in o pikseldeki bölgeyle ne kadar benzer olduğunu gösterir. Benzerlik değeri 0 ile 1 arasında değişir. 1'e yakınsa, o bölge template'e çok benzer demektir.

location = np.where(result >= 0.9) #result matrisinde 0.9'dan büyük olan piksellerin koordinatlarını verir. Bu koordinatlar, template'in bulunduğu bölgelerin koordinatlarıdır.

for point in zip(*location[::-1]): #zip(*location[::-1]) ile koordinatları ters sırada alırız. Bu, cv2.rectangle fonksiyonunun beklediği şekilde koordinatları verir.
    cv2.rectangle(img, point, (point[0] + template.shape[1], point[1] + template.shape[0]), (0, 255, 0), 2) #template'in bulunduğu bölgeyi yeşil bir dikdörtgenle çizer. point, dikdörtgenin sol üst köşesinin koordinatlarıdır. (point[0] + template.shape[1], point[1] + template.shape[0]) ise dikdörtgenin sağ alt köşesinin koordinatlarıdır.



cv2.imshow("result", result)
cv2.imshow("detected", img)
cv2.waitKey(0)
cv2.destroyAllWindows() 