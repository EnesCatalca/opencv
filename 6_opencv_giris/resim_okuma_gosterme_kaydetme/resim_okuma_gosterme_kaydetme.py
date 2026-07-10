import cv2

img = cv2.imread(r"6_opencv_giris\resim_okuma_gosterme_kaydetme\klon.jpg", 0) #resmi gri tonlamali olarak okur cv.IMREAD_GRAYSCALE bir şey, 0 da resmi gray yapıyor. 
#print(img)#gorsel açıklmazsa none döner açılırsa matriksini gösterir.

cv2.namedWindow("image",cv2.WINDOW_NORMAL) #pencere boyutunu ayarlamamızı sağlar

cv2.imshow("image",img) #gorseli ekranda gösterir açılan pencerinin ismi Gorsel
cv2.imwrite("images/klon1.jpg",img) #gorseli kaydeder
cv2.waitKey(0) #ekranda gösterme süresi 0 sonsuz
cv2.destroyAllWindows() #açılan tüm pencereleri kapatır projelerin sonunda kullanmakta yarar var.
