import cv2
import numpy as np
import matplotlib.pyplot as plt

resim = cv2.imread("biber.jpg", 0)

height, width = resim.shape

lbp = np.zeros((height, width), dtype=np.uint8)

for i in range(1, height - 1):
    for j in range(1, width - 1):

        merkez = resim[i, j]

        binary = 0

        if resim[i-1, j-1] >= merkez:
            binary += 1
        if resim[i-1, j] >= merkez:
            binary += 2
        if resim[i-1, j+1] >= merkez:
            binary += 4
        if resim[i, j+1] >= merkez:
            binary += 8
        if resim[i+1, j+1] >= merkez:
            binary += 16
        if resim[i+1, j] >= merkez:
            binary += 32
        if resim[i+1, j-1] >= merkez:
            binary += 64
        if resim[i, j-1] >= merkez:
            binary += 128

        lbp[i, j] = binary

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.imshow(resim, cmap="gray")
plt.title("Orijinal Resim")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(lbp, cmap="gray")
plt.title("LBP Oznitelik Resmi")
plt.axis("off")

plt.show()