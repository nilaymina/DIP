import cv2
import numpy as np
import time


def my_ssd(resim, template):
    resim_f = resim.astype(np.float64)
    template_f = template.astype(np.float64)

    H, W = resim_f.shape
    h, w = template_f.shape

    sonuc_h = H - h + 1
    sonuc_w = W - w + 1
    sonuc = np.zeros((sonuc_h, sonuc_w), dtype=np.float64)

    for y in range(sonuc_h):
        for x in range(sonuc_w):
            bolge = resim_f[y:y + h, x:x + w]
            fark = bolge - template_f
            sonuc[y, x] = np.sum(fark ** 2)

    return sonuc


def my_ncc(resim, template):
    resim_f = resim.astype(np.float64)
    template_f = template.astype(np.float64)

    H, W = resim_f.shape
    h, w = template_f.shape

    t_sifir_ort = template_f - np.mean(template_f)
    t_norm = np.sum(t_sifir_ort ** 2)

    sonuc_h = H - h + 1
    sonuc_w = W - w + 1
    sonuc = np.zeros((sonuc_h, sonuc_w), dtype=np.float64)

    for y in range(sonuc_h):
        for x in range(sonuc_w):
            bolge = resim_f[y:y + h, x:x + w]
            b_sifir_ort = bolge - np.mean(bolge)
            b_norm = np.sum(b_sifir_ort ** 2)

            payda = np.sqrt(t_norm * b_norm)
            if payda > 0:
                sonuc[y, x] = np.sum(t_sifir_ort * b_sifir_ort) / payda
            else:
                sonuc[y, x] = 0.0

    return sonuc


template = cv2.imread("template_matching_veri_seti/sablon_parca.png", cv2.IMREAD_GRAYSCALE)
fikstur_a = cv2.imread("template_matching_veri_seti/fikstur_A.png", cv2.IMREAD_GRAYSCALE)
fikstur_b = cv2.imread("template_matching_veri_seti/fikstur_B.png", cv2.IMREAD_GRAYSCALE)

t0 = time.perf_counter()
sonuc_my_ssd = my_ssd(fikstur_a, template)
sure_my_ssd = time.perf_counter() - t0

t0 = time.perf_counter()
sonuc_cv_ssd = cv2.matchTemplate(fikstur_a, template, cv2.TM_SQDIFF)
sure_cv_ssd = time.perf_counter() - t0

t0 = time.perf_counter()
sonuc_my_ncc = my_ncc(fikstur_a, template)
sure_my_ncc = time.perf_counter() - t0

t0 = time.perf_counter()
sonuc_cv_ncc = cv2.matchTemplate(fikstur_a, template, cv2.TM_CCOEFF_NORMED)
sure_cv_ncc = time.perf_counter() - t0

ssd_fark = np.abs(sonuc_my_ssd - sonuc_cv_ssd)
ncc_fark = np.abs(sonuc_my_ncc - sonuc_cv_ncc)

print("=== Piksel Farki ve Calisma Suresi Karsilastirmasi ===")
print(f"SSD  -> Max piksel farki: {ssd_fark.max():.6f} | Ortalama fark: {ssd_fark.mean():.6f}")
print(f"SSD  -> my_ssd: {sure_my_ssd:.4f} sn | OpenCV TM_SQDIFF: {sure_cv_ssd:.6f} sn")
print(f"NCC  -> Max piksel farki: {ncc_fark.max():.6f} | Ortalama fark: {ncc_fark.mean():.6f}")
print(f"NCC  -> my_ncc: {sure_my_ncc:.4f} sn | OpenCV TM_CCOEFF_NORMED: {sure_cv_ncc:.6f} sn")

h, w = template.shape
ssd_b = my_ssd(fikstur_b, template)
ncc_b = my_ncc(fikstur_b, template)

ssd_skor_b = 1.0 - (ssd_b / ssd_b.max())

print("\n=== fikstur_B Uzerinde Tespit Sonuclari ===")
for ad, harita in [("my_ssd", ssd_skor_b), ("my_ncc", ncc_b)]:
    for esik in [0.6, 0.8]:
        ys, xs = np.where(harita >= esik)
        kutular = []
        skorlar = []

        for i in range(len(xs)):
            kutular.append([int(xs[i]), int(ys[i]), w, h])
            skorlar.append(float(harita[ys[i], xs[i]]))

        indeksler = cv2.dnn.NMSBoxes(kutular, skorlar, esik, 0.3)
        tespit_sayisi = len(indeksler) if len(indeksler) > 0 else 0
        print(f"{ad} | Esik {esik} -> Tespit sayisi: {tespit_sayisi}")