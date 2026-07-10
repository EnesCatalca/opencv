import cv2

cap = cv2.VideoCapture(0)


fileName = "6_opencv_giris\\video_kaydetme\\webcam.avi"
codec = cv2.VideoWriter_fourcc('w', 'M', 'V', '2')
frameRate = 30
resulotion = (640, 480)
videoFileOutput = cv2.VideoWriter(fileName, codec, frameRate, resulotion)

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)#0 olursa x ekseninde, 1 olursa y ekseninde çevirir
    videoFileOutput.write(frame)

    cv2.imshow("Webcam Live", frame)
    if cv2.waitKey(1000) & 0xFF == ord('q'):
        break

videoFileOutput.release()   
cap.release()
cv2.destroyAllWindows()