import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.graph_objects as go

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="SleepGuard  | Prediksi Gangguan Tidur",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CUSTOM CSS (NIGHT WELLNESS GLASSMORPHISM + HIGH CONTRAST TEXT)
# ==========================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Background gradien gelap */
    .stApp {
        background: radial-gradient(circle at top right, #1e1b4b, #0f172a 55%, #090d16 100%);
        color: #f8fafc !important;
    }

    /* Memaksa seluruh teks, label input, slider, dan sidebar berwarna terang & jelas */
    p, span, label, li, .stMarkdown, .stCaption,
    h1, h2, h3, h4, h5, h6,
    [data-testid="stWidgetLabel"] p,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] li,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] strong {
        color: #f1f5f9 !important;
    }

    /* Memperjelas teks caption agar abu-abu terang, bukan gelap */
    [data-testid="stCaptionContainer"] p,
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
        color: #cbd5e1 !important;
    }

    /* Memperjelas kotak input, number input & dropdown */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div,
    input {
        background-color: #1e293b !important;
        color: #f8fafc !important;
        border-color: rgba(148, 163, 184, 0.35) !important;
    }

    /* Warna teks opsi di dalam menu dropdown */
    ul[role="listbox"] li {
        background-color: #1e293b !important;
        color: #f8fafc !important;
    }
    ul[role="listbox"] li:hover {
        background-color: #334155 !important;
    }

    /* Hero Banner */
    .hero-box {
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.25) 0%, rgba(168, 85, 247, 0.18) 100%);
        border: 1px solid rgba(165, 180, 252, 0.3);
        border-radius: 20px;
        padding: 28px 32px;
        margin-bottom: 24px;
        backdrop-filter: blur(12px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
    }
    .hero-badge {
        display: inline-block;
        background: rgba(129, 140, 248, 0.25);
        color: #c7d2fe !important;
        border: 1px solid rgba(129, 140, 248, 0.45);
        padding: 4px 12px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 10px;
    }
    .hero-title {
        font-size: 2.1rem;
        font-weight: 700;
        margin: 0;
        background: linear-gradient(90deg, #ffffff, #c7d2fe);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-subtitle {
        color: #e2e8f0 !important;
        font-size: 0.98rem;
        margin-top: 8px;
        margin-bottom: 0;
        line-height: 1.5;
    }

    /* Glass Card */
    .glass-card {
        background: rgba(30, 41, 59, 0.65);
        border: 1px solid rgba(148, 163, 184, 0.2);
        border-radius: 18px;
        padding: 22px;
        backdrop-filter: blur(10px);
        margin-bottom: 16px;
    }

    /* Mini Metric Card */
    .metric-mini {
        background: rgba(15, 23, 42, 0.75);
        border: 1px solid rgba(148, 163, 184, 0.2);
        border-radius: 14px;
        padding: 14px 16px;
        text-align: center;
    }
    .metric-label {
        font-size: 0.78rem;
        color: #94a3b8 !important;
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }
    .metric-value {
        font-size: 1.35rem;
        font-weight: 700;
        color: #ffffff !important;
        margin-top: 4px;
    }

    /* Result Banner */
    .result-normal {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.25), rgba(5, 150, 105, 0.15));
        border: 1px solid rgba(52, 211, 153, 0.5);
        border-radius: 18px;
        padding: 22px;
    }
    .result-insomnia {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.25), rgba(217, 119, 6, 0.15));
        border: 1px solid rgba(251, 191, 36, 0.5);
        border-radius: 18px;
        padding: 22px;
    }
    .result-apnea {
        background: linear-gradient(135deg, rgba(244, 63, 94, 0.25), rgba(225, 29, 72, 0.15));
        border: 1px solid rgba(251, 113, 133, 0.5);
        border-radius: 18px;
        padding: 22px;
    }

    /* Tombol Utama */
    div.stButton > button {
        background: linear-gradient(90deg, #6366f1 0%, #8b5cf6 100%);
        color: #ffffff !important;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        font-size: 1rem;
        letter-spacing: 0.3px;
        box-shadow: 0 6px 20px rgba(99, 102, 241, 0.45);
        transition: all 0.25s ease;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 25px rgba(139, 92, 246, 0.6);
        color: #ffffff !important;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0b1120 !important;
        border-right: 1px solid rgba(148, 163, 184, 0.18);
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LOAD MODEL & ENCODERS
# ==========================================
@st.cache_resource
def load_artifacts():
    model = joblib.load('model_sleep_rf.pkl')
    encoders = joblib.load('encoders_sleep.pkl')
    return model, encoders

try:
    model, encoders = load_artifacts()
except Exception as e:
    st.error(f"Gagal memuat file model (.pkl). Pastikan 'model_sleep_rf.pkl' dan 'encoders_sleep.pkl' berada di folder yang sama. Detail: {e}")
    st.stop()

# ==========================================
# 4. SIDEBAR INFORMASI MODEL & PANDUAN
# ==========================================
with st.sidebar:
    st.markdown("### 🌙 SleepGuard")
    st.caption("Sistem Skrining Dini Kualitas & Gangguan Tidur Berbasis Machine Learning")
    st.divider()

    st.markdown("**Spesifikasi Model:**")
    st.markdown("""
    - **Algoritma:** Random Forest Classifier
    - **Dataset:** Sleep Health & Lifestyle
    - **Jumlah Fitur:** 8 Parameter Utama
    - **Target Kelas:** Normal, Insomnia, Sleep Apnea
    """)
    st.divider()

    st.markdown("**Keterangan Kelas:**")
    st.markdown("""
    - 🟢 **Normal:** Pola tidur sehat tanpa indikasi gangguan klinis.
    - 🟡 **Insomnia:** Kesulitan memulai atau mempertahankan tidur nyenyak.
    - 🔴 **Sleep Apnea:** Gangguan pernapasan berulang saat tidur yang memicu kelelahan.
    """)
    st.divider()
    st.caption("⚠️ *Disclaimer: Aplikasi ini merupakan prototipe akademik Pembelajaran Mesin dan bukan pengganti diagnosis dokter.*")

# ==========================================
# 5. HERO HEADER
# ==========================================
st.markdown("""
<div class="hero-box">
    <div class="hero-badge"> MACHINE LEARNING HEALTH ANALYTICS</div>
    <h1 class="hero-title">SleepGuard — Analisis & Prediksi Gangguan Tidur</h1>
    <p class="hero-subtitle">
        Evaluasi risiko <b>Insomnia</b> dan <b>Sleep Apnea</b> secara instan berdasarkan pola durasi tidur, 
        tingkat stres, aktivitas fisik, dan profil fisiologis menggunakan model <b>Random Forest</b>.
    </p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# 6. LAYOUT UTAMA (2 KOLOM: INPUT & HASIL)
# ==========================================
left_col, right_col = st.columns([1.05, 1.15], gap="large")

with left_col:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("#### 📋 Parameter Profil & Gaya Hidup")
    st.caption("Sesuaikan seluruh indikator di bawah ini dengan kondisi harian Anda.")

    c1, c2 = st.columns(2)
    with c1:
        gender = st.selectbox("Jenis Kelamin", encoders['Gender'].classes_)
        age = st.number_input("Usia (Tahun)", min_value=15, max_value=90, value=28)
    with c2:
        occupation = st.selectbox("Pekerjaan", encoders['Occupation'].classes_)
        bmi_category = st.selectbox("Kategori BMI", encoders['BMI Category'].classes_)

    st.markdown("---")
    sleep_duration = st.slider(" Durasi Tidur per Hari (Jam)", 4.0, 10.0, 7.2, step=0.1)
    quality_of_sleep = st.slider(" Kualitas Tidur Subjektif (Skala 1–10)", 1, 10, 7)
    physical_activity = st.slider(" Aktivitas Fisik Harian (Menit/Hari)", 10, 120, 45, step=5)
    stress_level = st.slider(" Tingkat Stres Harian (Skala 1–10)", 1, 10, 5)

    st.markdown("<br>", unsafe_allow_html=True)
    st.button(...) (" Jalankan Analisis Prediksi", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with right_col:
    st.markdown("####  Ringkasan Indikator Saat Ini")
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f'<div class="metric-mini"><div class="metric-label">Durasi</div><div class="metric-value">{sleep_duration}j</div></div>', unsafe_allow_html=True)
    with m2:
        st.markdown(f'<div class="metric-mini"><div class="metric-label">Kualitas</div><div class="metric-value">{quality_of_sleep}/10</div></div>', unsafe_allow_html=True)
    with m3:
        st.markdown(f'<div class="metric-mini"><div class="metric-label">Stres</div><div class="metric-value">{stress_level}/10</div></div>', unsafe_allow_html=True)
    with m4:
        st.markdown(f'<div class="metric-mini"><div class="metric-label">Aktivitas</div><div class="metric-value">{physical_activity}m</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Encode input
    gender_enc = encoders['Gender'].transform([gender])[0]
    occ_enc = encoders['Occupation'].transform([occupation])[0]
    bmi_enc = encoders['BMI Category'].transform([bmi_category])[0]

    input_data = pd.DataFrame([[
        gender_enc, age, occ_enc, sleep_duration,
        quality_of_sleep, physical_activity, stress_level, bmi_enc
    ]], columns=[
        'Gender', 'Age', 'Occupation', 'Sleep Duration',
        'Quality of Sleep', 'Physical Activity Level',
        'Stress Level', 'BMI Category'
    ])

    pred_idx = model.predict(input_data)[0]
    pred_proba = model.predict_proba(input_data)[0]
    classes = encoders['Target'].classes_
    pred_label = encoders['Target'].inverse_transform([pred_idx])[0]
    confidence = np.max(pred_proba) * 100

    # Kartu Hasil Utama
    if pred_label == "Normal":
        st.markdown(f"""
        <div class="result-normal">
            <div style="font-size:0.85rem; color:#6ee7b7; font-weight:600; letter-spacing:0.5px;">HASIL KLASIFIKASI MODEL</div>
            <h2 style="margin:6px 0; color:#ffffff;">🟢 Tidur Normal (Sehat)</h2>
            <p style="margin:0; color:#d1fae5; font-size:0.95rem;">
                Tingkat Keyakinan Prediksi: <b>{confidence:.1f}%</b> — Pola tidur dan gaya hidup Anda berada dalam rentang yang seimbang.
            </p>
        </div>
        """, unsafe_allow_html=True)
        tips = [
            "Pertahankan durasi tidur konsisten 7–8 jam setiap malam.",
            "Jaga rutinitas aktivitas fisik minimal 30–45 menit per hari.",
            "Pertahankan indeks massa tubuh (BMI) dan manajemen stres yang stabil."
        ]
    elif pred_label == "Insomnia":
        st.markdown(f"""
        <div class="result-insomnia">
            <div style="font-size:0.85rem; color:#fcd34d; font-weight:600; letter-spacing:0.5px;">HASIL KLASIFIKASI MODEL</div>
            <h2 style="margin:6px 0; color:#ffffff;">🟡 Terindikasi Insomnia</h2>
            <p style="margin:0; color:#fef3c7; font-size:0.95rem;">
                Tingkat Keyakinan Prediksi: <b>{confidence:.1f}%</b> — Kombinasi durasi tidur, tingkat stres, atau kualitas tidur menunjukkan risiko insomnia.
            </p>
        </div>
        """, unsafe_allow_html=True)
        tips = [
            "Terapkan <i>sleep hygiene</i>: hindari layar gadget minimal 45 menit sebelum tidur.",
            "Batasi konsumsi kafein setelah pukul 14.00 dan lakukan relaksasi pernapasan.",
            "Tetapkan jam bangun dan jam tidur yang sama setiap hari, termasuk akhir pekan."
        ]
    else:
        st.markdown(f"""
        <div class="result-apnea">
            <div style="font-size:0.85rem; color:#fda4af; font-weight:600; letter-spacing:0.5px;">HASIL KLASIFIKASI MODEL</div>
            <h2 style="margin:6px 0; color:#ffffff;">🔴 Terindikasi Sleep Apnea</h2>
            <p style="margin:0; color:#ffe4e6; font-size:0.95rem;">
                Tingkat Keyakinan Prediksi: <b>{confidence:.1f}%</b> — Profil fisiologis (seperti kategori BMI, usia, atau pola tidur) mengarah pada risiko gangguan pernapasan saat tidur.
            </p>
        </div>
        """, unsafe_allow_html=True)
        tips = [
            "Perhatikan pengelolaan berat badan ideal karena faktor BMI sangat memengaruhi jalan napas.",
            "Hindari posisi tidur telentang (coba posisi miring) untuk mengurangi dengkuran berat.",
            "Segera konsultasikan ke dokter spesialis tidur jika sering terbangun terengah-engah."
        ]

    st.markdown("<br>", unsafe_allow_html=True)

    # Grafik Horizontal Bar Probabilitas Interaktif (Plotly)
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown("#### 📈 Distribusi Probabilitas Kelas")

    color_map = {
        "Normal": "#10b981",
        "Insomnia": "#f59e0b",
        "Sleep Apnea": "#f43f5e"
    }
    bar_colors = [color_map.get(c, "#6366f1") for c in classes]

    fig = go.Figure(go.Bar(
        x=[round(p * 100, 1) for p in pred_proba],
        y=classes,
        orientation='h',
        marker=dict(
            color=bar_colors,
            line=dict(color='rgba(255,255,255,0.2)', width=1)
        ),
        text=[f"<b>{p*100:.1f}%</b>" for p in pred_proba],
        textposition='auto',
        textfont=dict(color='white', size=13)
    ))

    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        height=210,
        margin=dict(l=10, r=20, t=10, b=10),
        xaxis=dict(
            range=[0, 105],
            showgrid=True,
            gridcolor='rgba(148, 163, 184, 0.18)',
            ticksuffix='%',
            color='#cbd5e1'
        ),
        yaxis=dict(
            color='#f8fafc',
            tickfont=dict(size=13)
        )
    )
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})

    # Rekomendasi Terstruktur
    st.markdown("#### 💡 Rekomendasi Tindakan")
    for t in tips:
        st.markdown(f"- {t}", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)