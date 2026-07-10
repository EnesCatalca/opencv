import cv2

windowName = "Camera"
cv2.namedWindow(windowName)

cap = cv2.VideoCapture(0)
print("Width: " + str(cap.get(3)))# 3 numaralı özellik genişlik, 4 numaralı özellik yükseklik
print("Height: " + str(cap.get(4)))

cap.set(3, 1280 ) #genişlik
cap.set(4, 720) #yükseklik

print("Width*: " + str(cap.get(3)))
print("Height*: " + str(cap.get(4)))

while True:
    ret, frame = cap.read()
    frame =cv2.flip(frame, 1)

    cv2.imshow(windowName, frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()