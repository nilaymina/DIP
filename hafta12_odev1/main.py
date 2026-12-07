import os
import cv2
import matplotlib.pyplot as plt

klasor = "template_matching_veri_seti"

resim = cv2.imread(os.path.join(klasor, "fikstur_A.png"))
gray = cv2.cvtColor(resim, cv2.COLOR_BGR2GRAY)
template = cv2.imread(os.path.join(klasor, "sablon_parca.png"), 0)
h, w = template.shape

yontemler = [
    cv2.TM_SQDIFF, cv2.TM_SQDIFF_NORMED,
    cv2.TM_CCORR, cv2.TM_CCORR_NORMED,
    cv2.TM_CCOEFF, cv2.TM_CCOEFF_NORMED
]
isimler = [
    "TM_SQDIFF", "TM_SQDIFF_NORMED",
    "TM_CCORR", "TM_CCORR_NORMED",
    "TM_CCOEFF", "TM_CCOEFF_NORMED"
]

plt.figure(figsize=(18, 6))

for i in range(6):
    sonuc = cv2.matchTemplate(gray, template, yontemler[i])
    min_skor, max_skor, min_konum, max_konum = cv2.minMaxLoc(sonuc)

    if yontemler[i] in [cv2.TM_SQDIFF, cv2.TM_SQDIFF_NORMED]:
        sol_ust = min_konum
    else:
        sol_ust = max_konum

    sag_alt = (sol_ust[0] + w, sol_ust[1] + h)

    kopya = resim.copy()
    cv2.rectangle(kopya, sol_ust, sag_alt, (0, 255, 0), 2)

    plt.subplot(2, 6, i + 1)
    plt.imshow(sonuc, cmap="gray")
    plt.title(isimler[i])
    plt.axis("off")

    plt.subplot(2, 6, i + 7)
    plt.imshow(cv2.cvtColor(kopya, cv2.COLOR_BGR2RGB))
    plt.title(f"{isimler[i]} {sol_ust}")
    plt.axis("off")

plt.tight_layout()
plt.show()