import cv2
import numpy as np
#erosion işlemi bir görüntüyü küçültmek için kullanılır. Erosion işlemi, bir görüntünün her pikselini, çevresindeki piksellerle karşılaştırarak, belirli bir yapısal eleman (kernel) kullanarak işlemi gerçekleştirir. Erosion işlemi, genellikle gürültüyü azaltmak, küçük nesneleri kaldırmak veya nesnelerin sınırlarını daraltmak için kullanılır. Erosion işlemi, genellikle binary (ikili) görüntülerde kullanılır, ancak gri tonlamalı görüntülerde de uygulanabilir. Erosion işlemi, genellikle dilation (genişletme) işlemi ile birlikte kullanılır, çünkü dilation işlemi bir görüntüyü büyütmek için kullanılır ve erosion işlemi ile birlikte kullanıldığında, nesnelerin sınırlarını daraltarak daha net bir görüntü elde edilir.
img = cv2.imread("images/klon.jpg",0) #0 ile resmi gri tonlamaya çeviriyoruz
kernel = np.ones((5,5),np.uint8) #5x5 boyutunda bir kernel oluşturuyoruz. np.uint8 ise kernelin veri tipidir.
erosion = cv2.erode(img, kernel, iterations=1) #erosion işlemi yapar. kernel ise işlemi uygulayacağımız matristir. iterations ise işlemi kaç kez uygulayacağımızı belirtir.
dilation = cv2.dilate(img, kernel, iterations=1) #dilation işlemi yapar. kernel ise işlemi uygulayacağımız matristir. iterations ise işlemi kaç kez uygulayacağımızı belirtir.
opening = cv2.morphologyEx(img, cv2.MORPH_OPEN, kernel) #opening işlemi yapar. kernel ise işlemi uygulayacağımız matristir. opening işlemi erosion ve dilation işlemlerinin birleşimidir. Önce erosion işlemi yapılır, ardından dilation işlemi yapılır. Bu işlem, gürültüyü azaltmak için kullanılır.
closeing = cv2.morphologyEx(img, cv2.MORPH_CLOSE, kernel) #closing işlemi yapar. kernel ise işlemi uygulayacağımız matristir. closing işlemi dilation ve erosion işlemlerinin birleşimidir. Önce dilation işlemi yapılır, ardından erosion işlemi yapılır. Bu işlem, nesnelerin sınırlarını genişletmek için kullanılır.
gradient = cv2.morphologyEx(img, cv2.MORPH_GRADIENT, kernel) #gradient işlemi yapar. kernel ise işlemi uygulayacağımız matristir. gradient işlemi dilation ve erosion işlemlerinin farkıdır. Bu işlem, nesnelerin sınırlarını belirginleştirmek için kullanılır.
tophat = cv2.morphologyEx(img, cv2.MORPH_TOPHAT, kernel) #tophat işlemi yapar. kernel ise işlemi uygulayacağımız matristir. tophat işlemi, orijinal görüntü ile opening işlemi sonucunda elde edilen görüntünün farkıdır. Bu işlem, küçük nesneleri veya detayları ortaya çıkarmak için kullanılır.


cv2.imshow("Original",img)
cv2.imshow("Erosion",erosion)
cv2.imshow("Dilation",dilation)
cv2.imshow("Opening",opening)
cv2.imshow("Closing",closeing)
cv2.imshow("Gradient",gradient)
cv2.imshow("Tophat",tophat)
cv2.waitKey(0)
cv2.destroyAllWindows()