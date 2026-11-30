import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("bw.jpeg", 0)


def gauss(resim):
    kernel = np.array([
        [2, 4, 5, 4, 2],
        [4, 9, 12, 9, 4],
        [5, 12, 15, 12, 5],
        [4, 9, 12, 9, 4],
        [2, 4, 5, 4, 2]
    ])
    kernel = kernel / np.sum(kernel)

    satirlar, sütunlar = resim.shape
    sonuc = np.zeros((satirlar, sütunlar))
    resim = np.pad(resim, 2, mode='edge')

    for i in range(satirlar):
        for j in range(sütunlar):
            toplam = 0
            for x in range(5):
                for y in range(5):
                    toplam += resim[i + x, j + y] * kernel[x, y]
            sonuc[i, j] = toplam

    return sonuc


def sobel(resim):
    sobel_x = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ])
    sobel_y = np.array([
        [-1, -2, -1],
        [0, 0, 0],
        [1, 2, 1]
    ])

    satirlar, sütunlar = resim.shape
    gx = np.zeros((satirlar, sütunlar))
    gy = np.zeros((satirlar, sütunlar))
    resim = np.pad(resim, 1, mode='edge')

    for i in range(satirlar):
        for j in range(sütunlar):
            toplam_x = 0
            toplam_y = 0
            for x in range(3):
                for y in range(3):
                    toplam_x += resim[i + x, j + y] * sobel_x[x, y]
                    toplam_y += resim[i + x, j + y] * sobel_y[x, y]
            gx[i, j] = toplam_x
            gy[i, j] = toplam_y

    buyukluk = np.sqrt(gx**2 + gy**2)
    aci = np.arctan2(gy, gx) * 180 / np.pi
    aci[aci < 0] += 180

    return buyukluk, aci


def nms(buyukluk, aci):
    satirlar, sütunlar = buyukluk.shape
    sonuc = np.zeros((satirlar, sütunlar))

    for i in range(1, satirlar - 1):
        for j in range(1, sütunlar - 1):
            yon = aci[i, j]

            if yon < 22.5 or yon >= 157.5:
                q = buyukluk[i, j + 1]
                r = buyukluk[i, j - 1]
            elif yon < 67.5:
                q = buyukluk[i + 1, j + 1]
                r = buyukluk[i - 1, j - 1]
            elif yon < 112.5:
                q = buyukluk[i + 1, j]
                r = buyukluk[i - 1, j]
            else:
                q = buyukluk[i + 1, j - 1]
                r = buyukluk[i - 1, j + 1]

            if buyukluk[i, j] >= q and buyukluk[i, j] >= r:
                sonuc[i, j] = buyukluk[i, j]

    return sonuc


def threshold(resim, alt_threshold, ust_threshold):
    satirlar, sütunlar = resim.shape
    sonuc = np.zeros((satirlar, sütunlar), dtype=np.uint8)

    guclu = 255
    zayif = 75

    for i in range(satirlar):
        for j in range(sütunlar):
            if resim[i, j] >= ust_threshold:
                sonuc[i, j] = guclu
            elif resim[i, j] >= alt_threshold:
                sonuc[i, j] = zayif

    stack = []
    for i in range(satirlar):
        for j in range(sütunlar):
            if sonuc[i, j] == guclu:
                stack.append((i, j))

    while len(stack) > 0:
        i, j = stack.pop()
        for x in range(-1, 2):
            for y in range(-1, 2):
                ni = i + x
                nj = j + y
                if 0 <= ni < satirlar and 0 <= nj < sütunlar:
                    if sonuc[ni, nj] == zayif:
                        sonuc[ni, nj] = guclu
                        stack.append((ni, nj))

    for i in range(satirlar):
        for j in range(sütunlar):
            if sonuc[i, j] == zayif:
                sonuc[i, j] = 0

    return sonuc


yumusamis = gauss(image)
buyukluk, aci = sobel(yumusamis)
suppressed = nms(buyukluk, aci)
kenarlar = threshold(suppressed, 50, 100)

plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.imshow(image, cmap='gray')
plt.title("Orijinal Resim")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.imshow(yumusamis, cmap='gray')
plt.title("Gauss")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.imshow(buyukluk, cmap='gray')
plt.title("Sobel")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.imshow(suppressed, cmap='gray')
plt.title("Non-Maximum Suppression")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.imshow(kenarlar, cmap='gray')
plt.title("Hysteresis Thresholding")
plt.axis("off")

plt.tight_layout()
plt.show()