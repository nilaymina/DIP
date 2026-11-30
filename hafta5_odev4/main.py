import cv2
import numpy as np

resim = cv2.imread("renkli_duvar.jpeg")

def bgr_to_hsv(resim):
    yukseklik, genislik, _ = resim.shape
    hsv_goruntu = np.zeros((yukseklik, genislik, 3), dtype=np.uint8)

    for i in range(yukseklik):
        for j in range(genislik):
            b, g, r = resim[i, j] / 255.0

            c_max = max(r, g, b)
            c_min = min(r, g, b)
            delta = c_max - c_min

            v = c_max

            if c_max == 0:
                s = 0
            else:
                s = delta / c_max

            if delta == 0:
                h = 0
            elif c_max == r:
                h = 60 * (((g - b) / delta) % 6)
            elif c_max == g:
                h = 60 * (((b - r) / delta) + 2)
            else:
                h = 60 * (((r - g) / delta) + 4)

            h_cv = round(h / 2)
            s_cv = round(s * 255)
            v_cv = round(v * 255)

            hsv_goruntu[i, j] = [h_cv, s_cv, v_cv]

    return hsv_goruntu

manuel_hsv = bgr_to_hsv(resim)
hazir_hsv = cv2.cvtColor(resim, cv2.COLOR_BGR2HSV)

fark = np.abs(manuel_hsv.astype(np.int16) - hazir_hsv.astype(np.int16))

print("Ortalama Hata:", np.mean(fark))