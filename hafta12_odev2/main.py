import cv2
import numpy as np
import json

template = cv2.imread("template_matching_veri_seti/sablon_parca.png", cv2.IMREAD_GRAYSCALE)
h, w = template.shape

donuk_templateler = [
    cv2.rotate(template, cv2.ROTATE_90_CLOCKWISE),
    cv2.rotate(template, cv2.ROTATE_180),
    cv2.rotate(template, cv2.ROTATE_90_COUNTERCLOCKWISE),
]

merkez = (w // 2, h // 2)
for aci in [-30, -20, -15, -10, -5, 5, 10, 15, 20, 30]:
    matris = cv2.getRotationMatrix2D(merkez, aci, 1.0)
    donuk = cv2.warpAffine(template, matris, (w, h), borderMode=cv2.BORDER_REPLICATE)
    donuk_templateler.append(donuk)

dosyalar = [
    ("fikstur_A", "template_matching_veri_seti/fikstur_A.png", "template_matching_veri_seti/fikstur_A_dogru_cevap.json"),
    ("fikstur_B", "template_matching_veri_seti/fikstur_B.png", "template_matching_veri_seti/fikstur_B_dogru_cevap.json"),
]

for ad, resim_yolu, json_yolu in dosyalar:
    resim = cv2.imread(resim_yolu, cv2.IMREAD_GRAYSCALE)
    sonuc = cv2.matchTemplate(resim, template, cv2.TM_CCOEFF_NORMED)

    print("===", ad, "===")

    for esik in [0.6, 0.8]:
        ys, xs = np.where(sonuc >= esik)
        kutular = []
        skorlar = []

        for i in range(len(xs)):
            x = int(xs[i])
            y = int(ys[i])
            kutular.append([x, y, w, h])
            skorlar.append(float(sonuc[y, x]))

        indeksler = cv2.dnn.NMSBoxes(kutular, skorlar, esik, 0.3)

        if len(indeksler) > 0:
            tespit_sayisi = len(indeksler)
        else:
            tespit_sayisi = 0

        print("Esik:", esik, "-> Tespit sayisi:", tespit_sayisi)

    with open(json_yolu, "r", encoding="utf-8") as f:
        veri = json.load(f)

    cepler = veri["cepler"]
    dogru_sayisi = 0
    yaricap = max(w, h) // 2 + 8

    for cep in cepler:
        cx, cy = cep["merkez_xy"]
        x1 = max(0, cx - yaricap)
        y1 = max(0, cy - yaricap)
        x2 = min(resim.shape[1], cx + yaricap)
        y2 = min(resim.shape[0], cy + yaricap)
        bolge = resim[y1:y2, x1:x2]

        skor_duz = cv2.matchTemplate(bolge, template, cv2.TM_CCOEFF_NORMED).max()
        skor_donuk = 0
        for donuk_t in donuk_templateler:
            skor = cv2.matchTemplate(bolge, donuk_t, cv2.TM_CCOEFF_NORMED).max()
            if skor > skor_donuk:
                skor_donuk = skor

        if skor_duz < 0.5 and skor_donuk < 0.5:
            tahmin = "boş"
        elif skor_donuk > skor_duz and skor_donuk >= 0.7:
            tahmin = "ters/eğik"
        elif skor_duz >= 0.8:
            tahmin = "doğru"
        else:
            tahmin = "kusurlu"

        durum = cep["durum"]
        aci = cep.get("aci_derece") or 0

        if durum == "bos" or durum == "boş":
            gercek = "boş"
        elif durum == "kusurlu" or cep.get("kusurlu", False):
            gercek = "kusurlu"
        elif durum in ["ters", "egik", "ters/egik", "ters/eğik"] or aci != 0:
            gercek = "ters/eğik"
        else:
            gercek = "doğru"

        if tahmin == gercek:
            dogru_sayisi += 1

        print(f"Cep ({cep['satir']}, {cep['sutun']}) | Tahmin: {tahmin} | Gercek: {gercek}")

    print("Basari:", dogru_sayisi, "/", len(cepler))
