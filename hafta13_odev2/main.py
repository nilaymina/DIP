
import cv2
import numpy as np
from skimage.feature import local_binary_pattern, hog
from skimage.feature import graycomatrix, graycoprops

resim = cv2.imread("biber.jpg")

if resim is None:
    print("Görüntü okunamadı!")
    exit()

roi = resim[96:288, 128:384]

if roi.size == 0 or roi.shape[0] < 16 or roi.shape[1] < 16:
    print("ROI geçersiz veya çok küçük!")
    exit()

gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)


# LBP: Yerel doku özelliklerini temsil eden 10 boyutlu histogram vektörü.
lbp = local_binary_pattern(gray, 8, 1, method="uniform")

lbp_hist, _ = np.histogram(
    lbp.ravel(),
    bins=np.arange(11),
    density=True
)

lbp_vektor = lbp_hist.flatten()


# HoG: Kenar yönelimlerini temsil eden 25668 boyutlu öznitelik vektörü.
hog_vektor = hog(
    gray,
    orientations=9,
    pixels_per_cell=(8, 8),
    cells_per_block=(2, 2),
    block_norm="L2-Hys",
    feature_vector=True
)


# GLCM: Gri seviye ilişkilerini temsil eden 20 boyutlu öznitelik vektörü.
gray_kucuk = (gray // 16).astype(np.uint8)

glcm = graycomatrix(
    gray_kucuk,
    distances=[1],
    angles=[0, np.pi/4, np.pi/2, 3*np.pi/4],
    levels=16,
    symmetric=True,
    normed=True
)

ozellikler = ["contrast", "dissimilarity", "homogeneity",
              "energy", "correlation"]

glcm_vektor = np.concatenate([
    graycoprops(glcm, ozellik).flatten()
    for ozellik in ozellikler
])


print("LBP öznitelik vektörü:")
print(lbp_vektor)
print("LBP boyutu:", lbp_vektor.shape)

print("\nHoG öznitelik vektörü:")
print(hog_vektor)
print("HoG boyutu:", hog_vektor.shape)

print("\nGLCM öznitelik vektörü:")
print(glcm_vektor)
print("GLCM boyutu:", glcm_vektor.shape)
