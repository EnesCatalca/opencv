import cv2

img = cv2.imread("images/starwars.jpg")
blurred_image = cv2.medianBlur(img, 7) #resmi bulanıklaştırır. 7, 7x7'lik bir matris kullanarak bulanıklaştırma yapar. Matris boyutu arttıkça bulanıklaşma artar.


laplacian = cv2.Laplacian(blurred_image, cv2.CV_64F).var() #laplacian operatörünü kullanarak bulanıklaşmış resmin kenarlarını bulur ve kenarların varyansını hesaplar. Varyans düşükse, resim bulanık demektir. Varyans yüksekse, resim net demektir.

if laplacian < 500:
    print("the image is blurry")




cv2.imshow("original", img)
cv2.imshow("blurred", blurred_image)
cv2.waitKey(0)
cv2.destroyAllWindows()