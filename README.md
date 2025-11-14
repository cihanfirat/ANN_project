# İşaret Dili (Türk Alfabesi) Tanıma Uygulaması

Bu proje, Türk İşaret Dili alfabesindeki harfleri (J ve Z hariç) tanımak için bir makine öğrenimi modeli kullanır. Proje iki ana bileşenden oluşur:

data_collector.py: Web kameranızı kullanarak kendi işaret dili veri setinizi oluşturmanızı sağlayan bir betiktir.

app.py: Eğitilmiş bir TensorFlow/Keras modelini kullanarak web kameranızdan gelen görüntüleri gerçek zamanlı olarak tahmin eden bir Flask web sunucusudur.

1. Nasıl Kullanılır?

   - Veri Toplama (data_collector.py)
   - Kendi modelinizi eğitmek veya mevcut modeli geliştirmek için veri toplamanız gerekir.

   - data_collector.py dosyasını bir metin düzenleyici ile açın.

   - HARF = 'Y' değişkenini toplamak istediğiniz harf ile değiştirin (örn: HARF = 'A').

   - ORNEK_SAYISI = 700 değişkenini her harf için kaç adet fotoğraf toplayacağınızı belirlemek için ayarlayın.

   - Terminal veya komut isteminden betiği çalıştırın:
     python data_collector.py

   - Bir kamera penceresi açılacaktır. Ekranda görünen yeşil kare (ROI - İlgi Alanı) içine elinizi konumlandırın.

   - Hazır olduğunuzda 'S' tuşuna basın. Betik, belirlediğiniz ORNEK_SAYISI kadar görüntüyü hızla kaydedecektir.

   - Bu işlemi alfabedeki tüm harfler için (A, B, C, D, E, F, G, H, I, K, L, M, N, O, P, Q, R, S, T, U, V, W, X, Y) tekrarlayın.

   - Tüm veriler, data/ klasörü altında (örn: data/A, data/B vb.) toplanacaktır.

2. Web Uygulamasını Çalıştırma (app.py)
   - Kendi modelinizi eğitip sign_language_real_model_best.h5 olarak kaydettikten sonra (veya hazır bir model dosyanız varsa), web uygulamasını başlatabilirsiniz.

python app.py
