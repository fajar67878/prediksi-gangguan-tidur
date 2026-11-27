# SleepGuard AI — Sistem Prediksi Kualitas & Gangguan Tidur

Aplikasi web berbasis **Machine Learning** menggunakan algoritma **Random Forest Classifier** untuk memprediksi potensi gangguan tidur (**Normal**, **Insomnia**, dan **Sleep Apnea**) berdasarkan profil fisiologis dan pola gaya hidup.

## Fitur Utama
- **Prediksi Real-Time:** Klasifikasi kondisi tidur secara instan dari 8 parameter utama.
- **Visualisasi Probabilitas:** Grafik interaktif distribusi peluang setiap kelas gangguan tidur.
- **Rekomendasi Tindakan:** Saran pola tidur yang menyesuaikan hasil klasifikasi pengguna.

## Struktur Folder
- `app.py` : Kode antarmuka dan logika prediksi aplikasi web Streamlit.
- `Model_Sleep_Disorder.ipynb` : Notebook Google Colab untuk preprocessing, pelatihan, dan evaluasi model.
- `model_sleep_rf.pkl` : Model Random Forest terlatih.
- `encoders_sleep.pkl` : Encoder fitur kategorikal dan label target.
- `Sleep_health_and_lifestyle_dataset.csv` : Dataset sumber dari Kaggle.
- `requirements.txt` : Daftar dependensi pustaka Python.

## Cara Menjalankan di Lokal
```bash
pip install -r requirements.txt
streamlit run app.py