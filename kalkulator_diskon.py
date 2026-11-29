import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Kalkulator Diskon",
    page_icon="🛍️",
    layout="centered"
)

# Judul aplikasi
st.title("🛍️ KALKULATOR DISKON")
st.write("Hitung harga belanja setelah mendapatkan diskon!")
st.divider()

# Fungsi buatan sendiri
def hitung_diskon(harga, diskon):
    potongan = harga * diskon / 100
    total = harga - potongan
    return potongan, total

# Widget 1: Input nama
nama = st.text_input("Masukkan nama pembeli")

# Widget 2: Input harga
harga = st.number_input(
    "Masukkan harga barang (Rp)",
    min_value=0,
    value=100000,
    step=10000
)

# Widget 3: Slider diskon
diskon = st.slider(
    "Pilih diskon (%)",
    min_value=0,
    max_value=100,
    value=20
)

# Widget 4: Pilihan kategori
kategori = st.selectbox(
    "Pilih kategori barang",
    ["Pakaian", "Makanan", "Elektronik", "Aksesoris"]
)

# Widget 5: Checkbox
member = st.checkbox("Saya anggota member")

# Tombol hitung
if st.button("HITUNG SEKARANG"):

    if nama == "":
        st.warning("Silakan masukkan nama pembeli!")

    elif harga <= 0:
        st.warning("Harga barang harus lebih dari 0!")

    else:
        # Diskon tambahan member
        if member:
            diskon += 5

        if diskon > 100:
            diskon = 100

        potongan, total = hitung_diskon(harga, diskon)

        st.success("Perhitungan berhasil!")

        st.subheader("📋 Hasil Perhitungan")
        st.write("Nama pembeli:", nama)
        st.write("Kategori:", kategori)
        st.write("Diskon:", str(diskon) + "%")

        st.metric(
            label="Total Harga Setelah Diskon",
            value=f"Rp {total:,.0f}",
            delta=f"-Rp {potongan:,.0f}"
        )

        st.write("Terima kasih sudah berbelanja! 🛍️")