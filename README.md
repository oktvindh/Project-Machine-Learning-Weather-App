# 🌦️ Prediksi Hujan Esok Hari (`RainTomorrow`) — `weatherAUS`

Aplikasi web interaktif berbasis **Streamlit** untuk memprediksi kemungkinan hujan pada hari berikutnya (`RainTomorrow`: `Yes` / `No`) berdasarkan data observasi meteorologi harian dari dataset **`weatherAUS`**. Proyek ini dirancang mengikuti siklus metodologi **CRISP-DM**, mulai dari pembersihan data, rekayasa fitur, perbandingan dan _hyperparameter tuning_ tiga algoritma klasifikasi, hingga _deployment_ model terbaik secara daring.

## 🔗 Tautan Aplikasi

- **Live Demo (Streamlit Community Cloud):** `https://project-machine-learning-weather-app-qz7n4ftcds9hv3bwfrqron.streamlit.app/`
- **Repositori GitHub:** `https://github.com/oktvindh/Project-Machine-Learing-Weather-App`

---

## ✨ Fitur Utama Aplikasi

- **Form Prediksi Cuaca Harian:** Pengguna dapat memasukkan parameter pengamatan cuaca hari ini (tanggal, lokasi stasiun, `RainToday`, curah hujan, suhu minimum/maksimum/jam 09:00 & 15:00, kelembapan, tekanan udara, serta arah dan kecepatan angin) untuk mendapatkan prediksi hujan esok hari beserta persentase probabilitasnya.
- **Informasi & Perbandingan Model:** Menampilkan algoritma terbaik terpilih (**Random Forest** berdasarkan _F1-Score_ tertinggi) dan ringkasan metrik evaluasi pada data uji.
- **Visualisasi Evaluasi Model:** Menampilkan grafik **ROC Curve**, **Precision-Recall Curve**, dan **Confusion Matrix** pada _test set_ langsung di dalam aplikasi web.
- **Optimasi Pemuatan Model:** Menggunakan `@st.cache_resource` dan artefak model terkompresi (`best_weather_model.pkl` dengan `joblib` `compress=3`) agar pemuatan aplikasi ringan dan cepat.

---

## 🧠 Metodologi (CRISP-DM)

1. **Data Understanding & Cleaning:**
   - Menggunakan dataset publik `weatherAUS.csv` (145.460 baris observasi cuaca di Australia).
   - Menghapus baris dengan target `RainTomorrow` yang kosong (`NaN`) dan mengonversi label menjadi biner (`Yes` = `1`, `No` = `0`).
   - Dataset memiliki ketidakseimbangan kelas (_class imbalance_) dengan proporsi sekitar 77% kelas `No` dan 22% kelas `Yes`, sehingga evaluasi difokuskan pada _Precision_, _Recall_, _F1-Score_, _ROC-AUC_, dan _PR-AUC_.

2. **Data Preparation & Feature Engineering:**
   - Membagi data menjadi **80% data latih** dan **20% data uji** menggunakan _stratified split_ (`stratify=y`) sebelum transformasi untuk mencegah kebocoran data (_data leakage_).
   - Mengekstraksi komponen waktu `Month` dan `Season` (_Summer_, _Autumn_, _Winter_, _Spring_) dari kolom `Date`.
   - Membuat fitur selisih meteorologi: `TempRange` (`MaxTemp - MinTemp`), `HumidityDiff` (`Humidity3pm - Humidity9am`), dan `PressureDiff` (`Pressure3pm - Pressure9am`).
   - Menghapus kolom dengan tingkat nilai hilang (_missing values_) tinggi (`Sunshine`, `Evaporation`, `Cloud9am`, `Cloud3pm`).
   - Membangun `ColumnTransformer` di dalam `Pipeline`: imputasi median + `StandardScaler` untuk fitur numerik, serta imputasi modus + `OneHotEncoder(handle_unknown="ignore")` untuk fitur kategorikal.

3. **Modeling & Hyperparameter Tuning:**
   - Melatih dan melakukan _hyperparameter tuning_ pada tiga algoritma klasifikasi (**Random Forest**, **Gradient Boosting**, dan **Decision Tree**) menggunakan `RandomizedSearchCV

## 📊 Hasil Evaluasi Model (`Test Set`)

| Model                 | Precision  |   Recall   |  F1-Score  |  ROC-AUC   |   PR-AUC   |
| :-------------------- | :--------: | :--------: | :--------: | :--------: | :--------: |
| **Random Forest**     |   0.5484   | **0.7531** | **0.6347** |   0.8719   |   0.7117   |
| **Gradient Boosting** | **0.7619** |   0.5170   |   0.6160   | **0.8804** | **0.7344** |
| **Decision Tree**     |   0.5103   |   0.7239   |   0.5987   |   0.8420   |   0.6517   |

- **Model Terpilih:** **Random Forest** dipilih sebagai model utama karena meraih **F1-Score tertinggi (`0.6347`)** dan **Recall tertinggi (`0.7531`)**, sehingga paling efektif menangkap potensi kejadian hujan aktual pada sistem peringatan dini cuaca.
- **Catatan Analisis:** **Gradient Boosting** meraih skor _ROC-AUC_ (`0.8804`), _PR-AUC_ (`0.7344`), dan _Precision_ (`0.7619`) tertinggi, sehingga berpotensi lebih optimal apabila diterapkan penyesuaian ambang batas probabilitas (_threshold tuning_).
