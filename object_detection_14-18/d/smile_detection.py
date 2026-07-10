import cv2
img = cv2.imread(r"object_detection_14-18\test_images\smile.jpg")
face_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\frontalface.xml")
smile_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\smile.xml")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

faces = face_cascade.detectMultiScale(gray, 1.6, 9)
for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
    roi_color = img[y:y + h, x:x + w]
    roi_gray = gray[y:y + h, x:x + w]#smile tespiti için gray dönüştürülür
    smiles = smile_cascade.detectMultiScale(roi_gray, 1.8, 20)
    for (sx, sy, sw, sh) in smiles:
        cv2.rectangle(roi_color, (sx, sy), (sx + sw, sy + sh), (0, 255, 0), 2)
cv2.imshow("Smile Detection", img)
cv2.waitKey()
cv2.destroyAllWindows()
