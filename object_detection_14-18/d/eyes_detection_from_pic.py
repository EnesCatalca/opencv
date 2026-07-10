import cv2

img = cv2.imread(r"object_detection_14-18\test_images\face.png")
face_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\frontalface.xml")
eye_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\eye.xml")
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
faces = face_cascade.detectMultiScale(img_gray, 1.3, 5)
for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0,255), 2)

roi = img[y:y + h, x:x + w]
roi_gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
eyes = eye_cascade.detectMultiScale(roi_gray, 1.3, 5)
for (ex, ey, ew, eh) in eyes:
    cv2.rectangle(roi, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)
cv2.imshow("img", img)

cv2.waitKey(0)
cv2.destroyAllWindows()