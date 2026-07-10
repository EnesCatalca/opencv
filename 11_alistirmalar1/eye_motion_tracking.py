import cv2
import numpy as np

vid = cv2.VideoCapture("videos/eye_motion.mp4")

while True:
    ret, frame = vid.read()
    if not ret:
        break

    roi = frame[80:210, 230:450]# frame[y1:y2,x1:x2]

    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    _,threshold = cv2.threshold(gray, 2, 255, cv2.THRESH_BINARY_INV)#INV kullanmazsak gözün beyaz kısmını buluruz, INV kullanarak gözün siyah kısmını buluyoruz

    contours,_ = cv2.findContours(threshold, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)#cismin sınırları bulunur.
    contours = sorted(contours, key=lambda x: cv2.contourArea(x), reverse=True) #contour alanına göre sıralama yaparız, en büyük alan gözün iç kısmıdır.                                                                                 
    
    for cnt in contours:
        (x, y, w, h) = cv2.boundingRect(cnt)#cnt'nin çevresine bir dikdörtgen çizilir, x ve y koordinatları, genişlik ve yükseklik bilgisi alınır.
        cv2.rectangle(roi, (x, y), (x + w, y + h), (0, 255, 0), 2) 
        cv2.line(roi, (x + w//2, y), (x + w//2, y + h), (0, 0, 255), 2) #gözün ortasından geçen bir çizgi çizilir.
        cv2.line(roi, (x, y + h//2), (x + w, y + h//2), (0, 0, 255), 2) #gözün ortasından geçen yatay bir çizgi çizilir.
        break

    frame[80:210, 230:450] = roi
    cv2.imshow("roi", roi)
    cv2.imshow("threshold", threshold)
    cv2.imshow("frame", frame)
    if cv2.waitKey(50) & 0xFF == ord("q"):
        break

vid.release()
cv2.destroyAllWindows()