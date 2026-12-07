import cv2
import numpy as np
import json

template = cv2.imread("template_matching_veri_seti/sablon_konveyor.png", cv2.IMREAD_GRAYSCALE)
h, w = template.shape

videolar = [
    ("konveyor_kolay", "template_matching_veri_seti/konveyor_kolay.mp4", "template_matching_veri_seti/konveyor_kolay_dogru_cevap.json", "cikti_konveyor_kolay.mp4"),
    ("konveyor_zor", "template_matching_veri_seti/konveyor_zor.mp4", "template_matching_veri_seti/konveyor_zor_dogru_cevap.json", "cikti_konveyor_zor.mp4"),
]

cizgi_x = 480
esik = 0.75
max_mesafe = 60

for ad, video_yolu, json_yolu, cikti_yolu in videolar:
    cap = cv2.VideoCapture(video_yolu)
    if not cap.isOpened():
        print("Hata: Video bulunamadi ->", video_yolu)
        continue

    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 30.0
    genislik = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    yukseklik = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*"avc1")
    out = cv2.VideoWriter(cikti_yolu, fourcc, fps, (genislik, yukseklik))

    sayac = 0
    takip_listesi = []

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
        yeni_merkezler = []

        if len(indeksler) > 0:
            for idx in indeksler.flatten():
                x, y, bw, bh = kutular[idx]
                cx = x + bw // 2
                cy = y + bh // 2
                yeni_merkezler.append((cx, cy))
                cv2.rectangle(kare, (x, y), (x + bw, y + bh), (0, 255, 0), 2)
                cv2.circle(kare, (cx, cy), 4, (255, 0, 0), -1)

        adaylar = []
        for t_idx, obj in enumerate(takip_listesi):
            for y_idx, (cx, cy) in enumerate(yeni_merkezler):
                mesafe = np.hypot(cx - obj["cx"], cy - obj["cy"])
                if mesafe < max_mesafe:
                    adaylar.append((mesafe, t_idx, y_idx))

        adaylar.sort(key=lambda item: item[0])

        eslesen_takip = set()
        eslesen_yeni = set()

        for mesafe, t_idx, y_idx in adaylar:
            if t_idx in eslesen_takip or y_idx in eslesen_yeni:
                continue
            eslesen_takip.add(t_idx)
            eslesen_yeni.add(y_idx)

            cx, cy = yeni_merkezler[y_idx]
            obj = takip_listesi[t_idx]
            obj["cx"] = cx
            obj["cy"] = cy
            obj["kayip"] = 0

            if obj["baslangic_x"] < cizgi_x and cx >= cizgi_x and not obj["sayildi"]:
                sayac += 1
                obj["sayildi"] = True

        guncel_takip = []
        for t_idx, obj in enumerate(takip_listesi):
            if t_idx not in eslesen_takip:
                obj["kayip"] += 1
            if obj["kayip"] <= 8:
                guncel_takip.append(obj)

        for y_idx, (cx, cy) in enumerate(yeni_merkezler):
            if y_idx not in eslesen_yeni:
                guncel_takip.append({
                    "cx": cx,
                    "cy": cy,
                    "baslangic_x": cx,
                    "sayildi": False,
                    "kayip": 0
                })

        takip_listesi = guncel_takip

        cv2.line(kare, (cizgi_x, 0), (cizgi_x, yukseklik), (0, 0, 255), 2)
        cv2.putText(kare, f"Sayac: {sayac}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
        out.write(kare)

    cap.release()
    out.release()

    with open(json_yolu, "r", encoding="utf-8") as f:
        veri = json.load(f)

    gercek_hedef = veri["cizgiyi_gecen_hedef_parca"]
    gercek_diger = veri["cizgiyi_gecen_diger_parca"]

    print(f"{ad} -> Bulunan: {sayac} | Gercek Hedef: {gercek_hedef} (Diger sekiller: {gercek_diger}) | Video: {cikti_yolu}")