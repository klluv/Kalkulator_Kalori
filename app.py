import streamlit as st

st.set_page_config(page_title="Kalkulator Kalori & Makro", page_icon="🍎")

st.title("Kalkulator Kebutuhan Kalori & Makronutrisi")
st.write("Silakan masukkan data diri Anda di bawah ini untuk mengetahui kebutuhan kalori harian dan target makronutrisi Anda.")

col1, col2 = st.columns(2)

with col1:
    pilihan_gender = st.selectbox("Jenis Kelamin", ["Pria", "Wanita"])
    berat_badan = st.number_input("Berat Badan (kg)", min_value=30.0, max_value=200.0, value=60.0, step=0.1)

with col2:
    usia = st.number_input("Usia (tahun)", min_value=10, max_value=100, value=20, step=1)
    tinggi_badan = st.number_input("Tinggi Badan (cm)", min_value=100.0, max_value=250.0, value=160.0, step=0.1)

pilihan_aktivitas = st.selectbox("Tingkat Aktivitas Harian", [
    "Sedentary (Sangat jarang olahraga / kerja kantoran)",
    "Lightly Active (Olahraga ringan 1-3 hari / minggu)",
    "Moderately Active (Olahraga sedang 3-5 hari / minggu)",
    "Very Active (Olahraga berat 6-7 hari / minggu)",
    "Extremely Active (Kerja fisik sangat berat / latihan 2x sehari)"
])

if st.button("Hitung Kebutuhan Saya", type="primary"):
    
    if pilihan_gender == "Pria":
        bmr = 66.5 + (13.75 * berat_badan) + (5.003 * tinggi_badan) - (6.75 * usia)
    else:
        bmr = 655.1 + (9.563 * berat_badan) + (1.850 * tinggi_badan) - (4.676 * usia)

    if "Sedentary" in pilihan_aktivitas:
        faktor = 1.2
    elif "Lightly" in pilihan_aktivitas:
        faktor = 1.375
    elif "Moderately" in pilihan_aktivitas:
        faktor = 1.55
    elif "Very Active" in pilihan_aktivitas:
        faktor = 1.725
    else:
        faktor = 1.9

    tdee = bmr * faktor
    protein = tdee * 0.0375
    lemak = tdee * 0.0277777778
    karbo = tdee * 0.15

    st.divider() 
    st.subheader("Hasil Perhitungan")
    
    st.info(f"**BMR (Kalori minimal untuk fungsi organ dasar):** {round(bmr)} kkal/hari")
    st.success(f"**Total Kebutuhan Kalori Harian (TDEE):** {round(tdee)} kkal/hari")
    
    st.write("### Target Makronutrisi Harian")
    st.write("Berikut adalah pecahan kalori Anda ke dalam gram agar berat badan tetap stabil (Maintenance):")
    
    m1, m2, m3 = st.columns(3)
    m1.metric(label="🥩 Protein (15%)", value=f"{round(protein)} g")
    m2.metric(label="🥑 Lemak (25%)", value=f"{round(lemak)} g")
    m3.metric(label="🍚 Karbohidrat (60%)", value=f"{round(karbo)} g")
