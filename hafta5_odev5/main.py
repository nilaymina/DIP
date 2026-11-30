import cv2
import matplotlib.pyplot as plt
import os

resim1 = cv2.imread("image_0_1222.jpg")
resim2 = cv2.imread("image_0_1531.jpg")
resim3 = cv2.imread("image_0_1699.jpg")
resim4 = cv2.imread("image_0_1922.jpg")
resim5 = cv2.imread("pngImg_52.jpg")

resimler = [resim1, resim2, resim3, resim4, resim5]

for i, resim in enumerate(resimler):
    gray = cv2.cvtColor(resim, cv2.COLOR_BGR2GRAY)

    renkli = cv2.applyColorMap(gray, cv2.COLORMAP_TURBO)

  
    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.imshow(gray, cmap="gray")
    plt.title("Grayscale Image")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.imshow(cv2.cvtColor(renkli, cv2.COLOR_BGR2RGB))
    plt.title("Colorized Image (TURBO)")
    plt.axis("off")

    plt.suptitle("Image " + str(i + 1))
    plt.show() 