import cv2
import numpy as np

circle = np.zeros((512,512,3), dtype=np.uint8) + 255
cv2.circle(circle, (256,256), 60, (255,0,0), -1) #daire çizelim

rectangle = np.zeros((512,512,3), dtype=np.uint8) + 255
cv2.rectangle(rectangle, (150,150), (350,350), (0,0,255), -1) #dikdörtgen çizelim

dst = cv2.addWeighted(circle, 0.4, rectangle, 0.6, 0) #70 circle, 30 rectangle


cv2.imshow("Circle", circle)
cv2.imshow("Rectangle", rectangle)
cv2.imshow("AddWeighted", dst)


cv2.waitKey(0)
cv2.destroyAllWindows()