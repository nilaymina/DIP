
import cv2
import numpy as np
import os
import matplotlib.pyplot as plt

from sklearn.metrics import confusion_matrix, accuracy_score
import pandas as pd

# Veri kümelerini yükleme
train = np.load("sonuc/ozellikler/train_features.npz")
test = np.load("sonuc/ozellikler/test_features.npz")

X_train = train["X"].astype(np.float32)
y_train = train["y"].astype(np.int32)

X_test = test["X"].astype(np.float32)
y_test = test["y"].astype(np.int32)

siniflar = [
    "airplanes",
    "Motorbikes",
    "watch",
    "bonsai",
    "butterfly"
]

os.makedirs("sonuc/modeller", exist_ok=True)

# Öznitelik boyutları
renk_boyut = 32
lbp_boyut = 10

# Öznitelikleri ayırma
X_train_renk = X_train[:, :renk_boyut]
X_test_renk = X_test[:, :renk_boyut]

X_train_lbp = X_train[:, renk_boyut:renk_boyut + lbp_boyut]
X_test_lbp = X_test[:, renk_boyut:renk_boyut + lbp_boyut]

X_train_hog = X_train[:, renk_boyut + lbp_boyut:]
X_test_hog = X_test[:, renk_boyut + lbp_boyut:]


# SVM eğitme fonksiyonu
def svm_egit(X, y, kernel):

    model = cv2.ml.SVM_create()
    model.setType(cv2.ml.SVM_C_SVC)
    model.setKernel(kernel)

    model.trainAuto(
        X,
        cv2.ml.ROW_SAMPLE,
        y,
        3
    )

    return model


# RTrees eğitme fonksiyonu
def rtrees_egit(X, y):

    var_type = np.zeros(
        (1, X.shape[1] + 1),
        dtype=np.uint8
    )

    var_type[0, -1] = cv2.ml.VAR_CATEGORICAL

    train_data = cv2.ml.TrainData_create(
        X,
        cv2.ml.ROW_SAMPLE,
        y.astype(np.float32),
        varType=var_type
    )

    model = cv2.ml.RTrees_create()
    model.setMaxDepth(20)
    model.setMinSampleCount(2)
    model.setMaxCategories(5)
    model.setTermCriteria(
        (cv2.TERM_CRITERIA_MAX_ITER, 100, 0)
    )

    model.train(train_data)

    return model


# Tahmin fonksiyonu
def tahmin_et(model, X):

    _, tahminler = model.predict(X)

    return tahminler.flatten().astype(np.int32)


# 1. TÜM ÖZNİTELİKLERLE MODELLERİN EĞİTİLMESİ

print("\nMODELLER EĞİTİLİYOR...")

svm_linear = svm_egit(
    X_train, y_train, cv2.ml.SVM_LINEAR
)

svm_rbf = svm_egit(
    X_train, y_train, cv2.ml.SVM_RBF
)

rtrees = rtrees_egit(X_train, y_train)


# Modelleri kaydetme
svm_linear.save("sonuc/modeller/svm_linear.xml")
svm_rbf.save("sonuc/modeller/svm_rbf.xml")
rtrees.save("sonuc/modeller/rtrees.xml")


# 2. DOĞRULUK VE KARIŞIKLIK MATRİSLERİ

modeller = {
    "Linear SVM": svm_linear,
    "RBF SVM": svm_rbf,
    "RTrees": rtrees
}

print("\nDOĞRULUK VE KARIŞIKLIK MATRİSLERİ")

model_sonuclari = []

for isim, model in modeller.items():

    tahminler = tahmin_et(model, X_test)

    dogruluk = accuracy_score(y_test, tahminler) * 100

    matris = confusion_matrix(
        y_test,
        tahminler,
        labels=[0, 1, 2, 3, 4]
    )

    print("\n", isim)
    print("Doğruluk:", round(dogruluk, 2), "%")
    print("Karışıklık matrisi:")
    print(matris)

    model_sonuclari.append({
        "Model": isim,
        "Doğruluk (%)": round(dogruluk, 2)
    })


# MODEL KARŞILAŞTIRMA TABLOSU
model_tablosu = pd.DataFrame(model_sonuclari)

print("\nMODEL KARŞILAŞTIRMA TABLOSU")
print(model_tablosu.to_string(index=False))

model_tablosu.to_csv(
    "sonuc/model_karsilastirma.csv",
    index=False
)


# 3. LINEAR SVM'Yİ FARKLI ÖZNİTELİKLERLE YENİDEN EĞİTME

ozellik_verileri = {
    "Yalnız Renk": (X_train_renk, X_test_renk),
    "Yalnız LBP": (X_train_lbp, X_test_lbp),
    "Yalnız HoG": (X_train_hog, X_test_hog),
    "Tüm Öznitelikler": (X_train, X_test)
}

sonuclar = []

print("\nÖZNİTELİK KARŞILAŞTIRMASI")

for isim, (Xtr, Xte) in ozellik_verileri.items():

    model = svm_egit(
        Xtr,
        y_train,
        cv2.ml.SVM_LINEAR
    )

    tahminler = tahmin_et(model, Xte)

    dogruluk = accuracy_score(y_test, tahminler) * 100

    sonuclar.append({
        "Öznitelik": isim,
        "Doğruluk (%)": round(dogruluk, 2)
    })

    print(isim, ":", round(dogruluk, 2), "%")

    dosya_adi = isim.lower().replace(" ", "_")
    model.save(
        "sonuc/modeller/svm_" + dosya_adi + ".xml"
    )


# ÖZNİTELİK KARŞILAŞTIRMA TABLOSU
ozellik_tablosu = pd.DataFrame(sonuclar)

print("\nÖZNİTELİK KARŞILAŞTIRMA TABLOSU")
print(ozellik_tablosu.to_string(index=False))

ozellik_tablosu.to_csv(
    "sonuc/ozellik_karsilastirma.csv",
    index=False
)


# 4. YANLIŞ SINIFLANDIRILAN GÖRÜNTÜLER

print("\nYANLIŞ SINIFLANDIRILAN GÖRÜNTÜLER")

# Önceki en iyi model: tüm öznitelikli Linear SVM
tahminler = tahmin_et(svm_linear, X_test)

yanlislar = np.where(tahminler != y_test)[0]

# Test verilerinin dosya yollarını oluşturma
test_yollari = []

for sinif in siniflar:

    klasor = os.path.join("sonuc", "test", sinif)

    for dosya in sorted(os.listdir(klasor)):

        yol = os.path.join(klasor, dosya)

        resim = cv2.imread(yol)

        if resim is not None:
            test_yollari.append(yol)


# İlk 5 yanlış sınıflandırılan görüntüyü gösterme
gosterilecek = yanlislar[:5]

plt.figure(figsize=(15, 7))

for sira, indeks in enumerate(gosterilecek):

    yol = test_yollari[indeks]

    resim = cv2.imread(yol)
    resim = cv2.cvtColor(resim, cv2.COLOR_BGR2RGB)

    gercek = siniflar[y_test[indeks]]
    tahmin = siniflar[tahminler[indeks]]

    plt.subplot(1, 5, sira + 1)
    plt.imshow(resim)
    plt.title(
        "Gerçek: " + gercek +
        "\nTahmin: " + tahmin
    )
    plt.axis("off")

    print(
        os.path.basename(yol),
        "| Gerçek:", gercek,
        "| Tahmin:", tahmin
    )

plt.tight_layout()
plt.show()
