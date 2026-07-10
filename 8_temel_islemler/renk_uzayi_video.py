import cv2

cap = cv2.VideoCapture(0) #kamera açalım videoyu bulamadım

while True:
    ret, frame = cap.read() #kameradan görüntü alalım

    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) #BGR'yi GRAY'ye çevirelim
    if ret == False: #görüntü alınamazsa döngüyü kır
        break

    cv2.imshow("Camera", frame) #kameradan gelen görüntüyü gösterelim
    if cv2.waitKey(1) & 0xFF == ord("q"): #q tuşuna basınca çıkalım
        break
cap.release() #kamerayı serbest bırakalım
cv2.destroyAllWindows()
