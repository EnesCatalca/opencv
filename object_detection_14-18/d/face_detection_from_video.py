import cv2

vid = cv2.VideoCapture(r"object_detection_14-18\test_videos\faces.mp4")

face_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\frontalface.xml")

while True:
    ret, frame = vid.read()

    frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(frame_gray, 1.1, 3)#scaleFactor=1.3, minNeighbors=5
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
    cv2.imshow("Face Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
vid.release()
cv2.destroyAllWindows()
