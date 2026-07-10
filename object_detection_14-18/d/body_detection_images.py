import cv2 

img = cv2.imread(r'object_detection_14-18\test_images\body.jpg')
body_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\fullbody.xml")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
bodies = body_cascade.detectMultiScale(gray, 1.8, 7)
for (x, y, w, h) in bodies:
    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
cv2.imshow("img", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
#bu dersin amacı cascade in insan tespit etmekte o kadar da iyi olmadığını göstermekti