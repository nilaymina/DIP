import cv2
import numpy as np
import json

template_konveyor = cv2.imread("template_matching_veri_seti/sablon_konveyor.png", cv2.IMREAD_GRAYSCALE)
template_fikstur = cv2.imread("template_matching_veri_seti/sablon_parca.png", cv2.IMREAD_GRAYSCALE)

video_yolu = "template_matching_veri_seti/konveyor_zor.mp4"
json_yolu = "template_matching_veri_seti/konveyor_zor_dogru_cevap.json"

with open(json_yolu, "r", encoding="utf-8") as f:
    veri = json.load(f)

gercek_hedef = veri["cizgiyi_gecen_hedef_parca"]
gercek_diger = veri["cizgiyi_gecen_diger_parca"]


def video_say(template, esik):
    h, w = template.shape
    cap = cv2.VideoCapture(video_yolu)
    cizgi_x = 480
    sayac = 0
    takip = []

    while True:
        ret, kare = cap.read()
        if not ret:
            break

        gri = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
        sonuc = cv2.matchTemplate(gri, template, cv2.TM_CCOEFF_NORMED)

        ys, xs = np.where(sonuc >= esik)
        kutular = []
        skorlar = []

        for i in range(len(xs)):
            x = int(xs[i])
            y = int(ys[i])
            kutular.append([x, y, w, h])
            skorlar.append(float(sonuc[y, x]))

        indeksler = cv2.dnn.NMSBoxes(kutular, skorlar, esik, 0.3)
        merkezler = []

        if len(indeksler) > 0:
            for idx in indeksler.flatten():
                x, y, bw, bh = kutular[idx]
                merkezler.append((x + bw // 2, y + bh // 2))

        eslesti = [False] * len(takip)
        yeni_takip = []

        for cx, cy in merkezler:
            en_yakin_indeks = -1
            en_kucuk_mesafe = 60

            for j in range(len(takip)):
                if not eslesti[j]:
                    mesafe = ((cx - takip[j][0]) ** 2 + (cy - takip[j][1]) ** 2) ** 0.5
                    if mesafe < en_kucuk_mesafe:
                        en_kucuk_mesafe = mesafe
                        en_yakin_indeks = j

            if en_yakin_indeks != -1:
                eslesti[en_yakin_indeks] = True
                onceki_x = takip[en_yakin_indeks][0]
                sayildi = takip[en_yakin_indeks][2]

                if onceki_x < cizgi_x and cx >= cizgi_x and not sayildi:
                    sayac += 1
                    sayildi = True

                yeni_takip.append([cx, cy, sayildi, 0])
            else:
                yeni_takip.append([cx, cy, False, 0])

        for j in range(len(takip)):
            if not eslesti[j]:
                takip[j][3] += 1
                if takip[j][3] <= 8:
                    yeni_takip.append(takip[j])

        takip = yeni_takip

    cap.release()
    return sayac


print(f"Gercek Hedef: {gercek_hedef} | Diger Sekiller (Kare Pul + Somun): {gercek_diger}\n")
print("| Esik | Bulunan Sayi | Fark (Bulunan - Gercek) |")
print("| :--- | :---: | :---: |")

esikler = [0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9]
for esik in esikler:
    bulunan = video_say(template_konveyor, esik)
    fark = bulunan - gercek_hedef
    print(f"| {esik:.2f} | {bulunan} | {fark:+d} |")

print("\n=== Fikstur Sablonu (sablon_parca.png) ile Video Testi ===")
for esik in [0.5, 0.6, 0.75]:
    bulunan_fikstur = video_say(template_fikstur, esik)
    print(f"Fikstur sablonu | Esik {esik:.2f} -> Bulunan: {bulunan_fikstur}")