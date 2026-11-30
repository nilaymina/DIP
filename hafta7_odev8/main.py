import cv2
import numpy as np
import matplotlib.pyplot as plt

resim = cv2.imread("girl.jpeg", 0)


def gauss_gurultu(resim, sigma=25):
    gurultu = np.random.normal(0, sigma, resim.shape)
    gurultulu_resim = resim.astype(float) + gurultu
    gurultulu_resim = np.clip(gurultulu_resim, 0, 255)
    return gurultulu_resim.astype(np.uint8)


def salt_pepper_gurultu(resim, oran=0.05):
    gurultulu_resim = resim.copy()
    piksel_sayisi = int(oran * resim.size)

    for i in range(piksel_sayisi):
        x = np.random.randint(0, resim.shape[0])
        y = np.random.randint(0, resim.shape[1])

        if np.random.rand() < 0.5:
            gurultulu_resim[x, y] = 0
        else:
            gurultulu_resim[x, y] = 255

    return gurultulu_resim


def dft_2d(resim):
    dft = np.fft.fft2(resim)
    kaydirilmis_dft = np.fft.fftshift(dft)
    return kaydirilmis_dft


gauss_resim = gauss_gurultu(resim, sigma=25)
salt_pepper_resim = salt_pepper_gurultu(resim, oran=0.05)

orijinal_harmonik = dft_2d(resim)
gauss_harmonik = dft_2d(gauss_resim)
salt_pepper_harmonik = dft_2d(salt_pepper_resim)

orijinal_spektrum = 20 * np.log(np.abs(orijinal_harmonik) + 1)
gauss_spektrum = 20 * np.log(np.abs(gauss_harmonik) + 1)
salt_pepper_spektrum = 20 * np.log(np.abs(salt_pepper_harmonik) + 1)

plt.figure(figsize=(15, 8))

plt.subplot(2, 3, 1)
plt.imshow(resim, cmap="gray")
plt.title("Orijinal Görüntü")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.imshow(gauss_resim, cmap="gray")
plt.title("Gauss Gürültülü Görüntü")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.imshow(salt_pepper_resim, cmap="gray")
plt.title("Salt-Pepper Görüntü")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.imshow(orijinal_spektrum, cmap="gray")
plt.title("Orijinal Harmonik Matris")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.imshow(gauss_spektrum, cmap="gray")
plt.title("Gauss Harmonik Matris")
plt.axis("off")

plt.subplot(2, 3, 6)
plt.imshow(salt_pepper_spektrum, cmap="gray")
plt.title("Salt-Pepper Harmonik Matris")
plt.axis("off")

plt.tight_layout()
plt.show()

print("Orijinal Harmonik Matris:")
print(np.abs(orijinal_harmonik))

print("\nGauss Harmonik Matris:")
print(np.abs(gauss_harmonik))

print("\nTuz-Biber Harmonik Matris:")
print(np.abs(salt_pepper_harmonik))