import cv2
import numpy as np

canvas = np.zeros((512, 512, 3), dtype="uint8") +255 #255 eklemezsek 0lardan oluşur o da siyah demek bgr da siyah bir ekran alırız. 255 ekleyerek beyaza çevirdik.

font1 = cv2.FONT_HERSHEY_SIMPLEX
font2 = cv2.FONT_HERSHEY_COMPLEX
font3 = cv2.FONT_HERSHEY_SCRIPT_SIMPLEX


cv2.putText(canvas, "OpenCV", (0,100),font2, 4, (0,0,0), cv2.LINE_AA) #yazı, koordinat, font, font boyutu, renk, kalınlık)

cv2.imshow("Canvas", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()
