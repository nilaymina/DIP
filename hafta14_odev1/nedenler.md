### Sonuç ve Değerlendirme

Üç farklı sınıflandırıcı, aynı eğitim ve test verileri üzerinde değerlendirilmiştir. Linear SVM %89,86, RBF SVM %88,51 ve RTrees %89,19 doğruluk oranı elde etmiştir. Bu sonuçlara göre en başarılı sınıflandırıcı Linear SVM olmuştur.

Daha sonra Linear SVM modeli farklı öznitelik gruplarıyla yeniden eğitilmiştir. Yalnızca renk histogramı kullanıldığında %53,38, yalnızca LBP kullanıldığında %64,86, yalnızca HoG kullanıldığında %91,22 ve tüm öznitelikler birlikte kullanıldığında %89,86 doğruluk elde edilmiştir.

En yüksek başarı oranı yalnızca HoG öznitelikleri kullanıldığında elde edilmiştir. Bu durum, görüntülerdeki kenar ve şekil bilgilerinin sınıflandırma açısından önemli olduğunu göstermektedir. Tüm özniteliklerin birleştirilmesi ise başarı oranını artırmamıştır.

Yanlış sınıflandırılan görüntüler incelendiğinde özellikle Motorbikes sınıfındaki bazı görüntülerin bonsai, butterfly ve airplanes sınıflarıyla karıştırıldığı görülmüştür. Görüntü arka planları, nesnelerin farklı açılardan çekilmesi, ışık koşulları ve sınıflar arasındaki görsel benzerlikler bu hataların olası nedenleri olarak değerlendirilmiştir.



### **Yanlış sınıflandırmaların olası nedenleri**

1\. **Gerçek: Motorbikes – Tahmin: bonsai**

- Motosikletin koyu renkli olması ve arka planla benzer tonlar içermesi renk özelliklerinin ayırt ediciliğini azaltmış olabilir.
- Görseldeki pencere ve çevre detayları da özellik çıkarımını etkilemiş olabilir.

2\. **Gerçek: Motorbikes – Tahmin: butterfly**

- Motosikletin mor renkli olması, renk histogramının diğer motosiklet görsellerinden farklı çıkmasına neden olmuş olabilir.
- Görseldeki insan figürü ve arka plan, motosikletin şekil özelliklerinin doğru çıkarılmasını zorlaştırmış olabilir.

3\. **Gerçek: Motorbikes – Tahmin: airplanes**

- Motosikletin yandan görünümü, yatay ve uzamış bir şekil oluşturuyor.
- Bu şekil özellikleri uçak görsellerindeki bazı kenar ve kontur özellikleriyle benzerlik göstermiş olabilir.

4\. **Gerçek: Motorbikes – Tahmin: bonsai**

- Motosikletin koyu renkli olması ve ahşap ağırlıklı arka plan, renk ve doku özelliklerinin karışmasına neden olmuş olabilir.
- Arka plandaki çizgiler ve gölgeler HoG özelliklerini etkilemiş olabilir.

5\. **Gerçek: watch – Tahmin: butterfly**

- Saatin yuvarlak kadranı ve üzerindeki karmaşık detaylar, kelebek görsellerindeki desen ve kenar özellikleriyle benzerlik göstermiş olabilir.
- Saatin metalik yüzeyi ve arka planın renkleri de sınıflandırmayı etkilemiş olabilir.

### **Genel değerlendirme**

Bu yanlış sınıflandırmalar incelendiğinde, arka planın, ışık koşullarının, nesnelerin farklı açılardan görüntülenmesinin ve renk farklılıklarının sınıflandırma başarısını etkileyebildiği görülmektedir. Ayrıca bazı nesnelerin şekil ve doku özelliklerinin farklı sınıflarla benzerlik göstermesi de yanlış tahminlere neden olabilir.

**Küçük bir not:** Bunlar görsellerden hareketle yapılmış olası açıklamalar; modelin hangi özelliğe dayanarak yanlış tahmin yaptığını tek başına bu görsellerden kesin olarak belirleyemeyiz. Raporunda da bu yüzden “olası nedenler” ifadesini kullanman doğru olur.