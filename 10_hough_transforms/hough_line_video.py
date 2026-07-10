import cv2
import numpy as np

vid = cv2.VideoCapture("videos/line.mp4")




while True:    
    ret, frame = vid.read()
    frame = cv2.resize(frame, (640, 480))
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)#görüntüdeki satı çizgileri tespit etmek için renk uzayını HSV'ye dönüştürüyoruz,
    lower_yellow = np.array([18, 94, 140])#sarı renk için alt sınır
    upper_yellow = np.array([48, 255, 255])#sarı renk için üst sınır
    
    mask = cv2.inRange(hsv, lower_yellow, upper_yellow)#sarı renk için maske oluşturuyoruz
    edges = cv2.Canny(mask, 75, 250)#maske üzerinde kenar tespiti yapıyoruz
    
    lines = cv2.HoughLinesP(edges, 1, np.pi/180, 50, maxLineGap=50, minLineLength=100)#kenar tespiti yapılan görüntü üzerinde hough dönüşümü uygulayarak çizgileri tespit ediyoruz

    for line in lines:
        x1, y1, x2, y2 = line[0]
        cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 5)#tespit edilen çizgileri orijinal görüntü üzerinde çiziyoruz
    cv2.imshow("Frame", frame)
    cv2.imshow("mask", mask)






    if cv2.waitKey(20) & 0xFF == ord("q") or not ret:
        break