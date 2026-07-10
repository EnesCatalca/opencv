import cv2

def nothing(x):
    pass

img1 = cv2.imread("images/aircraft.jpg")
img1 = cv2.resize(img1,(640,480))

img2  = cv2.imread("images/balls.jpg")
img2 = cv2.resize(img2,(640,480))

output = cv2.addWeighted(img1,0.5,img2,0.5,0) #iki resmi alpha ve beta değerlerine göre karıştırır. 0.5, 0.5, 0, yani her iki resmin de %50'sini kullanarak karıştırır. Alpha ve beta değerleri toplamı 1 olmalıdır. Alpha değeri arttıkça img1'in etkisi artar, beta değeri arttıkça img2'nin etkisi artar.

windowName = "Transition Program"
cv2.namedWindow(windowName)

cv2.createTrackbar("Alpha-Beta",windowName,0,1000,nothing)

while True:
    cv2.imshow(windowName,output)
    alpha = cv2.getTrackbarPos("Alpha-Beta",windowName)/1000
    beta = 1-alpha
    
    output = cv2.addWeighted(img1,alpha,img2,beta,0)
    print(alpha,beta)
    
    if cv2.waitKey(1) == 27:
        break

cv2.destroyAllWindows()





