import streamlit as st

st.set_page_config(page_title="Aplikasi Matematika", layout="wide")
st.title("Aplikasi Perhitungan Interaktif")
st.write("Pilih operasi perhitungan yang ingin Anda lakukan:")
operation = st.selectbox("Pilih Operasi", ["Kalkulator", "Konversi Suhu", "Baris Fibonanci"])
st.write("")
if operation == "Kalkulator":
    st.header("Kalkulator Sederhana")
    num1 = st.number_input("Masukkan angka pertama:", value=0.0)
    num2 = st.number_input("Masukkan angka kedua:", value=0.0)
    operasi = st.selectbox("Pilih operasi:", ["+", "-", "X", "÷"])
    if st.button("Hitung"):
        if operasi == "+":
            hasil = num1 + num2
        elif operasi == "-":
            hasil = num1 - num2
        elif operasi == "X":
            hasil = num1 * num2
        elif operasi == "÷":
            hasil = num1 / num2 if num2 != 0 else "Error: Pembagian tidak boleh nol"
        st.success(f"Hasil: {hasil}")

elif operation == "Konversi Suhu":
    st.header("Konversi Suhu")
    suhu = st.number_input("Masukkan suhu:", value=0.0)
    suhu_awal = st.selectbox("Dari:", ["Celcius", "Fahrenheit", "Reamur"])
    suhu_tujuan = st.selectbox("Ke:", ["Celcius", "Fahrenheit", "Reamur"])
    konversi = st.button("Konversi")
    if konversi:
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

        st.success(f"Hasil: {hasil} °{suhu_tujuan}")

elif operation == "Baris Fibonanci":
    st.header("Baris Fibonanci")
    input_n = st.number_input("Masukkan jumlah bilangan Fibonanci yang diinginkan:", min_value=1, value=1)
    if st.button("Hasil"):
        fib_sequence = []
        a, b = 0, 1
        for _ in range(input_n):
            fib_sequence.append(a)
            a, b = b, a + b
        st.success(f"Baris Fibonanci: {', '.join(map(str, fib_sequence))}")