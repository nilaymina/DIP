import cv2
import numpy as np
import matplotlib.pyplot as plt

resim = cv2.imread("biber.jpg", 0)

n = 3
yukseklik, genislik = resim.shape

cikti = np.zeros((yukseklik, genislik), dtype=np.uint8)

for i in range(n // 2, yukseklik - n // 2):
    for j in range(n // 2, genislik - n // 2):
        komsuluk = resim[i - n // 2 : i + n // 2 + 1, j - n // 2 : j + n // 2 + 1]
        histogram = np.zeros(8)

        for x in range(n):
            for y in range(n):
                seviye = komsuluk[x, y] // 32
                histogram[seviye] += 1

        en_yuksek = np.argmax(histogram)
        cikti[i, j] = en_yuksek

cikti = cikti * 32

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(resim, cmap="gray")
plt.title("Orijinal Görüntü")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(cikti, cmap="gray")
plt.title("Histogram Sonucu")
plt.axis("off")

plt.show()

cv2.imwrite("histogram_sonuc.png", cikti)