import cv2
import numpy as np
from matplotlib import pyplot as plt

#img = np.zeros((500,500),np.uint8) #500x500 boyutunda siyah bir resim oluşturuyoruz. np.uint8 ise resmin veri tipidir.
#cv2.rectangle(img,(0,60),(200,150),(255,255,255),-1) #resmin üzerine beyaz bir dikdörtgen çiziyoruz. (0,60) ve (200,150) dikdörtgenin sol üst ve sağ alt köşelerinin koordinatlarıdır. (255,255,255) ise dikdörtgenin rengidir. -1 ise dikdörtgenin dolu olduğunu belirtir.
img = cv2.imread("images/smile.jpg")
b,g,r = cv2.split(img) #resmi b,g,r kanallarına ayırıyoruz.


cv2.imshow("Original",img)
#plt.hist(img.ravel(),256,[0,256]) #resmin histogramını çiziyoruz. ravel() ile resmi tek boyutlu hale getiriyoruz. 256 ise histogramın kaç bin olacağını belirtir. [0,256] ise histogramın hangi aralıkta olacağını belirtir.
plt.hist(b.ravel(),256,[0,256],color='blue')
plt.hist(g.ravel(),256,[0,256],color='green')
plt.hist(r.ravel(),256,[0,256],color='red')
plt.show()

cv2.waitKey(0)
cv2.destroyAllWindows()