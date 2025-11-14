import cv2
import os
import time

# --- Ayarlar ---
DATA_DIR = 'data'  # Görüntülerin kaydedileceği ana klasör
HARF = 'A'         # HANGİ HARFİ TOPLUYORSUNUZ? (Bunu her seferinde değiştirin)
ORNEK_SAYISI = 300 # Her harf için kaç örnek toplanacak?
# ---------------

# Kayıt klasörünü oluştur (örn: data/A)
SAVE_PATH = os.path.join(DATA_DIR, HARF)
if not os.path.exists(SAVE_PATH):
    os.makedirs(SAVE_PATH)

print(f"'{HARF}' harfi için veri toplanacak. Kayıt Yeri: {SAVE_PATH}")
print(f"Başlamak için kameraya bakın ve 'S' tuşuna basın...")

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Hata: Kamera açılamadı.")
    exit()

count = 0
# Kamera çözünürlüğünü 400x400'e ayarlamayı deneyelim
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 400)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 400)

# ROI (Region of Interest - İlgi Alanı) koordinatları
# app.py'de kullandığımız [50:350, 50:350] alanı
x1, y1 = 50, 50
x2, y2 = 350, 350

while count < ORNEK_SAYISI:
    ret, frame = cap.read()
    if not ret:
        print("Hata: Frame okunamadı.")
        break
    
    # Görüntüyü 400x400'e zorla (eğer ayar çalışmazsa)
    frame = cv2.resize(frame, (400, 400))
    # Görüntüyü ayna gibi çevir (daha sezgisel olması için)
    frame = cv2.flip(frame, 1)
    
    # Kopyasını al, çünkü ROI'yi işleyeceğiz
    frame_copy = frame.copy()

    # ROI'yi (çalışma alanımızı) ekrana çiz
    cv2.rectangle(frame_copy, (x1, y1), (x2, y2), (0, 255, 0), 2)
    
    # ROI'yi al
    roi = frame[y1:y2, x1:x2]
    # Gri tonlamaya çevir
    roi_gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

    # Geri sayım ve durumu göster
    if count == 0:
        cv2.putText(frame_copy, f"'{HARF}' ICIN 'S'YE BASIN", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    else:
        cv2.putText(frame_copy, f"KAYDEDILIYOR... {count}/{ORNEK_SAYISI}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow('Veri Toplayici', frame_copy)

    key = cv2.waitKey(100) # 100ms bekle

    if key == ord('q'):
        break
    if key == ord('s'):
        # 's' tuşuna basıldığında kaydetmeye başla
        while count < ORNEK_SAYISI:
            ret, frame = cap.read()
            if not ret: break
            frame = cv2.resize(frame, (400, 400))
            frame = cv2.flip(frame, 1)
            frame_copy = frame.copy()
            
            # ROI'yi al ve griye çevir
            roi = frame[y1:y2, x1:x2]
            roi_gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
            
            # Kaydet
            save_file = os.path.join(SAVE_PATH, f'{int(time.time() * 1000)}.jpg')
            cv2.imwrite(save_file, roi_gray)
            
            count += 1
            
            # Ekranda durumu göster
            cv2.rectangle(frame_copy, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame_copy, f"KAYDEDILIYOR... {count}/{ORNEK_SAYISI}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.imshow('Veri Toplayici', frame_copy)
            cv2.waitKey(50) # Her kayıt arası 50ms bekle (farklı açılar için zaman tanır)

cap.release()
cv2.destroyAllWindows()