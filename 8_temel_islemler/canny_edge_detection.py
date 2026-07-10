import cv2
import numpy as np

#cv2.Canny(image, threshold1, threshold2, edges=None, apertureSize=None, L2gradient=None)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    edges = cv2.Canny(frame, 100, 175)# threshold1: düşük eşik değeri, threshold2: yüksek eşik değeri

    cv2.imshow('frame', frame)
    cv2.imshow('edges', edges)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()
