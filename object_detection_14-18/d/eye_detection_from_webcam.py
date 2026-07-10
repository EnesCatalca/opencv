import cv2

webcam = cv2.VideoCapture(0)#0 bilgisayarın kendi kamerasını açar,
face_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\frontalface.xml")
eye_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\eye.xml")
while True:
    _ü,frame = webcam.read()
    frame = cv2.flip(frame, 1)
    frame = cv2.resize(frame, (480, 360))
    frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(frame_gray, 1.1, 9)
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        roi_frame = frame[y:y+h, x:x+w]
        roi_gray = cv2.cvtColor(roi_frame, cv2.COLOR_BGR2GRAY)
        eyes = eye_cascade.detectMultiScale(roi_gray)
        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(roi_frame, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)
    cv2.imshow("frame", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
webcam.release()
cv2.destroyAllWindows()