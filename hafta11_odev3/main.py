import cv2
import numpy as np
import matplotlib.pyplot as plt

resim = cv2.imread("biber.jpg")
gray = cv2.cvtColor(resim, cv2.COLOR_BGR2GRAY)
gray = cv2.resize(gray, (128, 128))

hog = cv2.HOGDescriptor((128, 128), (16, 16), (8, 8), (8, 8), 9)
features = hog.compute(gray)
print("HOG ozellik sayisi:", len(features))

gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0)
gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1)
magnitude, angle = cv2.cartToPolar(gx, gy, angleInDegrees=True)

hog_goruntu = np.zeros((128, 128), dtype=np.uint8)

for y in range(0, 128, 8):
    for x in range(0, 128, 8):
        bolge = angle[y:y+8, x:x+8]
        agirlik = magnitude[y:y+8, x:x+8]

        histogram, _ = np.histogram(bolge, bins=9, range=(0, 360), weights=agirlik)
        yon = np.argmax(histogram) * 40 + 20

        merkez_x = x + 4
        merkez_y = y + 4
        uzunluk = 3

        dx = int(uzunluk * np.cos(np.radians(yon)))
        dy = int(uzunluk * np.sin(np.radians(yon)))

        cv2.line(hog_goruntu, (merkez_x - dx, merkez_y - dy), (merkez_x + dx, merkez_y + dy), 255, 1)

plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.imshow(gray, cmap="gray")
plt.title("Orijinal Resim")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(hog_goruntu, cmap="gray")
plt.title("HOG Ozellikleri")
plt.axis("off")

plt.show()