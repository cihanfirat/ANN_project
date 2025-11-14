import tensorflow as tf
import numpy as np
import cv2
import base64
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

try:
    # YENİ EĞİTİLEN MODELİ YÜKLE
    model = tf.keras.models.load_model('sign_language_real_model_best.h5')
    print("Gerçek veri modeli (sign_language_real_model_best.h5) başarıyla yüklendi.")
except Exception as e:
    print(f"Model yüklenirken hata: {e}")
    model = None

# ÖNEMLİ: Bu listenin sırası, 'data' klasörünüzün ALFABETİK sırasıyla AYNI OLMALI.
# (J ve Z hariç)
CLASS_NAMES = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 
             'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y']

# --- BU FONKSİYONU ÇOK BASİTLEŞTİRİYORUZ ---
def preprocess_image(base64_string):
    img_data = base64.b64decode(base64_string.split(',')[1])
    nparr = np.frombuffer(img_data, np.uint8)
    img_color = cv2.imdecode(nparr, cv2.IMREAD_COLOR) # Görüntü (400, 400, 3)
    
    # 1. Görüntüyü ayna gibi çevir (Veri toplarken yaptığımız gibi)
    img_color = cv2.flip(img_color, 1)

    # 2. İlgi Alanı (ROI) belirle (Veri toplarken kullandığımız alan)
    img_roi_color = img_color[50:350, 50:350]

    # 3. Gri Tonlamaya Çevir (Modeli böyle eğittik)
    img_gray = cv2.cvtColor(img_roi_color, cv2.COLOR_BGR2GRAY)
    
    # 4. Modeli eğitildiği (64, 64) boyuta getir
    img_resized = cv2.resize(img_gray, (64, 64), interpolation=cv2.INTER_AREA)
    
    # 5. Normalizasyon ve Yeniden Şekillendirme
    img_normalized = img_resized.astype('float32') / 255.0
    # Modelin beklediği şekil: (1, 64, 64, 1)
    img_reshaped = img_normalized.reshape(1, 64, 64, 1) 
    
    return img_reshaped
# --- GÜNCELLEME BİTTİ ---


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model yüklenemedi.'}), 500
        
    try:
        data = request.json
        image_data = data['image']
        
        processed_image = preprocess_image(image_data)
        
        prediction = model.predict(processed_image)
        
        predicted_class_index = np.argmax(prediction, axis=1)[0]
        predicted_class_name = CLASS_NAMES[predicted_class_index]
        confidence = float(np.max(prediction))
        
        return jsonify({
            'prediction': predicted_class_name,
            'confidence': confidence
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)