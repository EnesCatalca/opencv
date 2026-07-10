import cv2

vid = cv2.VideoCapture(0)
face_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\frontalface.xml")

while True:
    ret, frame = vid.read()
    frame = cv2.flip(frame, 1)#aynalama
    frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(frame_gray, 1.6, 9)# face tespitinde kullanılan parametreler  2. parametre ne kadar küçük olursa o kadar çok yüz tespit edilir ama yanlış tespitlerde artar 3. parametrenin amacı ise tespit edilen yüzlerin birbirine ne kadar yakın olması gerektiğidir. Bu parametre de küçük olursa birbirine yakın yüzler daha kolay tespit edilir ama yanlış tespitlerde artar
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
    cv2.imshow("Face Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
vid.release()
cv2.destroyAllWindows()