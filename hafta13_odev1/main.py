import cv2
import numpy as np

resim = cv2.imread("biber.jpg")

roi = resim[96:288, 128:384]

hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

h = cv2.calcHist([hsv], [0], None, [16], [0, 180])
s = cv2.calcHist([hsv], [1], None, [8], [0, 256])
v = cv2.calcHist([hsv], [2], None, [8], [0, 256])

vektor = np.concatenate([h / h.sum(), s / s.sum(), v / v.sum()]).flatten()

print(vektor)
print("Vektör boyutu:", vektor.size)
cv2.imshow("ROI", roi)
cv2.waitKey(0)
cv2.destroyAllWindows()