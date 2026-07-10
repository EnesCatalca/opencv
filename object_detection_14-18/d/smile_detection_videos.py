import cv2

vid = cv2.VideoCapture(r"object_detection_14-18\test_videos\smile.mp4")
face_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\frontalface.xml")
smile_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\smile.xml")
while True:
    ret, frame = vid.read()
    frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(frame_gray, 1.3, 5)#yüz tespiti
    for (x, y, w, h) in faces:      
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 3)
        roi_gray = frame_gray[y:y + h, x:x + w]#yüz alanını hapsederiz 
        roi_color = frame[y:y + h, x:x + w]
        smiles = smile_cascade.detectMultiScale(roi_gray, 1.1, 2)#roi alanında gülümseme tespiti yaparız
        for (sx, sy, sw, sh) in smiles:
                cv2.rectangle(roi_color, (sx, sy), (sx + sw, sy + sh), (0, 255, 0), 2)
    cv2.imshow("Smile Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
vid.release()
cv2.destroyAllWindows()
