import streamlit as st

st.set_page_config(page_title="Aplikasi Matematika", layout="wide")

st.title(":pager: Aplikasi Perhitungan Interaktif")

menu = st.radio("Silakan pilih fitur:", ["Kalkulator", "Konversi Suhu", "Deret Fibonanci"], horizontal=True)
st.divider()

if menu == "Kalkulator":
    st.subheader(":1234: Kalkulator")
    col1, col2 = st.columns(2)
    with col1:
        angka1 = st.number_input("Angka pertama", value=0.0)
    with col2:
        angka2 = st.number_input("Angka kedua", value=0.0)

    operasi = st.radio("Operasi", ["Tambah (+)", "Kurang (-)", "Kali (x)", "Bagi (÷)"])

    if st.button("Hitung"):
        if operasi.startswith("Tambah"):
            hasil = angka1 + angka2
        elif operasi.startswith("Kurang"):
            hasil = angka1 - angka2
        elif operasi.startswith("Kali"):
            hasil = angka1 * angka2
        else:
            hasil = angka1 / angka2 if angka2 != 0 else "Tidak bisa dibagi 0"
        st.success(f"Hasil perhitungan = {hasil}")

elif menu == "Konversi Suhu":
    st.subheader(":thermometer: Konversi Suhu")
    suhu = st.number_input("Masukkan nilai suhu", value=0.0)
    suhu_awal = st.radio("Dari:", ["Celcius", "Fahrenheit", "Reamur"], horizontal=True, key="awal")
    suhu_tujuan = st.radio("Ke:", ["Celcius", "Fahrenheit", "Reamur"], horizontal=True, key="tujuan")

    if st.button("Konversi", key="btn_konversi"):
        if suhu_awal == suhu_tujuan:
            hasil = suhu
        elif suhu_awal == "Celcius" and suhu_tujuan == "Fahrenheit":
            hasil = (suhu * 9/5) + 32
        elif suhu_awal == "Celcius" and suhu_tujuan == "Reamur":
            hasil = suhu * 4/5
        elif suhu_awal == "Fahrenheit" and suhu_tujuan == "Celcius":
            hasil = 5/9 * (suhu - 32)
        elif suhu_awal == "Fahrenheit" and suhu_tujuan == "Reamur":
            hasil = 4/9 * (suhu - 32)
        elif suhu_awal == "Reamur" and suhu_tujuan == "Celcius":
            hasil = 5/4 * suhu
        elif suhu_awal == "Reamur" and suhu_tujuan == "Fahrenheit":
            hasil = (9/4 * suhu) + 32

        st.success(f"Hasil konversi: {hasil:.2f} °{suhu_tujuan}")

elif menu == "Deret Fibonanci":
    st.subheader(":fax: Deret Fibonanci")
    jumlah = st.number_input("Tampilkan berapa angka?", min_value=1, value=5, step=1)

    if st.button("Tampilkan"):
        a, b = 0, 1
        deret = []
        for _ in range(jumlah):
            deret.append(a)
            a, b = b, a + b
        st.info(f"Deret Fibonanci: {', '.join(map(str, deret))}")
