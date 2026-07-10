import cv2


face_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\frontalface.xml")
eye_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\eye.xml")

vid = cv2.VideoCapture(r"object_detection_14-18\test_videos\eye.mp4")

while True: #önce yüz tespit edip yüzün olduğu pixxelleri alıp o bölgeyi roi_frame o bölge üzerinden göz tespiti yapacağız
    ret, frame = vid.read()
    frame = cv2.resize(frame, (480, 360))
    frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(frame_gray, 1.3, 5)
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        roi_frame = frame[y:y + h, x:x + w]
        roi_gray = cv2.cvtColor(roi_frame, cv2.COLOR_BGR2GRAY)
        eyes = eye_cascade.detectMultiScale(roi_gray)
        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_frame, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)
    cv2.imshow("frame", frame)
    
    
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break  
vid.release()
cv2.destroyAllWindows()