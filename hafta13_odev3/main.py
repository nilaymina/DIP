
import cv2
import numpy as np
from skimage.feature import local_binary_pattern, hog
from skimage.feature import graycomatrix, graycoprops

resim1 = cv2.imread("biber.jpg")
resim2 = cv2.imread("renkli_duvar.jpeg")

if resim1 is None or resim2 is None:
    print("Görüntüler okunamadı!")
    exit()

# Aynı boyutta ROI seçimi (192x256)
roi1 = resim1[50:242, 50:306]
roi2 = resim2[30:222, 50:306]

if roi1.shape[:2] != roi2.shape[:2]:
    print("ROI boyutları eşit değil!")
    exit()

gray1 = cv2.cvtColor(roi1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(roi2, cv2.COLOR_BGR2GRAY)


# LBP öznitelik vektörleri
lbp1 = local_binary_pattern(gray1, 8, 1, method="uniform")
lbp2 = local_binary_pattern(gray2, 8, 1, method="uniform")

lbp_hist1, _ = np.histogram(lbp1.ravel(), bins=np.arange(11), density=True)
lbp_hist2, _ = np.histogram(lbp2.ravel(), bins=np.arange(11), density=True)

lbp_vektor1 = lbp_hist1.flatten()
lbp_vektor2 = lbp_hist2.flatten()


# HoG öznitelik vektörleri
hog_vektor1 = hog(
    gray1,
    orientations=9,
    pixels_per_cell=(8, 8),
    cells_per_block=(2, 2),
    block_norm="L2-Hys",
    feature_vector=True
)

hog_vektor2 = hog(
    gray2,
    orientations=9,
    pixels_per_cell=(8, 8),
    cells_per_block=(2, 2),
    block_norm="L2-Hys",
    feature_vector=True
)


# GLCM öznitelik vektörleri
gray_kucuk1 = (gray1 // 16).astype(np.uint8)
gray_kucuk2 = (gray2 // 16).astype(np.uint8)

glcm1 = graycomatrix(
    gray_kucuk1,
    distances=[1],
    angles=[0, np.pi/4, np.pi/2, 3*np.pi/4],
    levels=16,
    symmetric=True,
    normed=True
)

glcm2 = graycomatrix(
    gray_kucuk2,
    distances=[1],
    angles=[0, np.pi/4, np.pi/2, 3*np.pi/4],
    levels=16,
    symmetric=True,
    normed=True
)

ozellikler = ["contrast", "dissimilarity", "homogeneity",
              "energy", "correlation"]

glcm_vektor1 = np.concatenate([
    graycoprops(glcm1, ozellik).flatten()
    for ozellik in ozellikler
])

glcm_vektor2 = np.concatenate([
    graycoprops(glcm2, ozellik).flatten()
    for ozellik in ozellikler
])


# Öklid uzaklığı hesaplama fonksiyonu
def oklid_uzakligi(vektor1, vektor2):
    toplam = 0

    for i in range(len(vektor1)):
        toplam += (vektor1[i] - vektor2[i]) ** 2

    return np.sqrt(toplam)


# Uzaklıkların hesaplanması
print("LBP Öklid Uzaklığı:",
      oklid_uzakligi(lbp_vektor1, lbp_vektor2))

print("HoG Öklid Uzaklığı:",
      oklid_uzakligi(hog_vektor1, hog_vektor2))

print("GLCM Öklid Uzaklığı:",
      oklid_uzakligi(glcm_vektor1, glcm_vektor2))

# Ek karşılaştırma: biber.jpg ile biber_benzer.jpg
resim3 = cv2.imread("biber_benzer.jpg")
if resim3 is None:
    print("biber_benzer.jpg okunamadı!")
    exit()

roi3 = resim3[50:242, 50:306]   # roi1 ile aynı bölge
gray3 = cv2.cvtColor(roi3, cv2.COLOR_BGR2GRAY)

lbp3 = local_binary_pattern(gray3, 8, 1, method="uniform")
lbp_vektor3, _ = np.histogram(lbp3.ravel(), bins=np.arange(11), density=True)

hog_vektor3 = hog(gray3, orientations=9, pixels_per_cell=(8, 8),
                  cells_per_block=(2, 2), block_norm="L2-Hys")

glcm3 = graycomatrix(gray3 // 16, distances=[1],
                     angles=[0, np.pi/4, np.pi/2, 3*np.pi/4],
                     levels=16, symmetric=True, normed=True)
glcm_vektor3 = np.concatenate([
    graycoprops(glcm3, ozellik).flatten() for ozellik in ozellikler
])

print("\nBenzer resim ile:")
print("LBP Öklid Uzaklığı:", oklid_uzakligi(lbp_vektor1, lbp_vektor3))
print("HoG Öklid Uzaklığı:", oklid_uzakligi(hog_vektor1, hog_vektor3))
print("GLCM Öklid Uzaklığı:", oklid_uzakligi(glcm_vektor1, glcm_vektor3))