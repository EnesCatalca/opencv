import cv2

vid = cv2.VideoCapture(r"object_detection_14-18\test_videos\car.mp4")
car_cascade = cv2.CascadeClassifier(r"object_detection_14-18\haarCascade\car.xml")
while True:
    ret, frame = vid.read()
    frame = cv2.resize(frame, (640, 480))
    frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cars = car_cascade.detectMultiScale(frame_gray, 1.2, 2)
    for (x, y, w, h) in cars:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 3)
    cv2.imshow("Car Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break   