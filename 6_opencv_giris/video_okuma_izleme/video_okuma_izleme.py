import cv2

cap = cv2.VideoCapture(r"6_opencv_giris\video_okuma_izleme\antalya.mp4")#bilgisayar kamerasını açmak için 0 kullanılır, harici kamera için 1,2 gibi numaralar kullanılabilir.

while True:
    ret, frame = cap.read() #ret videodan kare alınıp alınamadığını, frame ise alınan kareyi tutar.
    if ret == 0:
        break #eğer kare alınamadıysa döngüden çıkar.

    frame = cv2.flip(frame, 1) #kameradan alınan görüntüyü y eksenine göre çevirir.
    
    cv2.imshow("Antalya", frame) #frame'i ekranda gösterir.
    if cv2.waitKey(10) & 0xFF == ord("q"):
        break # 1 milisaniye bekler ve 'q' tuşuna basılırsa döngüden çıkar.

cap.release() #kamera kaynağını serbest bırakır.
cv2.destroyAllWindows() #tüm OpenCV pencerelerini kapatır.
