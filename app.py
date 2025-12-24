import streamlit as st
import time
import matplotlib.pyplot as plt

# ===============================
# ALGORITMA SORTING
# ===============================

def bubble_sort(arr):
    data = arr.copy()
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ===============================
# STREAMLIT UI
# ===============================

st.title("📊 Analisis Kompleksitas Algoritma")
st.subheader("Pengurutan Daftar Harga Barang")


# ===============================
# STUDI KASUS
# ===============================

with st.expander("📌 Studi Kasus Permasalahan", expanded=True):

    st.markdown("""
    ### Studi Kasus: Pengurutan Daftar Harga Barang

    Dalam sebuah sistem penjualan, seperti toko atau minimarket, 
    terdapat data harga barang yang harus dikelola dengan baik. 
    Salah satu kebutuhan utama adalah **mengurutkan harga barang** 
    dari yang termurah hingga termahal untuk membantu proses analisis 
    dan pengambilan keputusan.

    Seiring bertambahnya jumlah barang, proses pengurutan dapat 
    memerlukan waktu yang berbeda-beda tergantung pada algoritma 
    yang digunakan. Oleh karena itu, diperlukan analisis kompleksitas 
    algoritma untuk mengetahui algoritma yang paling efisien.
    """)

    st.markdown("""
    ### Permasalahan
    Bagaimana perbedaan efisiensi waktu antara:
    - Algoritma **Bubble Sort (Iteratif)**
    - Algoritma **Merge Sort (Rekursif)**

    dalam mengurutkan daftar harga barang dengan jumlah data yang berbeda?
    """)

    st.markdown("""
    ### Tujuan
    - Mengurutkan daftar harga barang berdasarkan input pengguna  
    - Mengukur waktu eksekusi masing-masing algoritma  
    - Membandingkan kompleksitas waktu algoritma iteratif dan rekursif  
    - Menentukan algoritma yang lebih efisien untuk data berukuran besar  
    """)

    st.markdown("""
    ### Algoritma yang Digunakan
    | Algoritma | Pendekatan | Kompleksitas Waktu |
    |----------|------------|-------------------|
    | Bubble Sort | Iteratif | O(n²) |
    | Merge Sort | Rekursif | O(n log n) |
    """)


st.write("""
Masukkan **daftar harga barang** yang ingin diurutkan.
Gunakan tanda **koma (,)** sebagai pemisah.
""")

# ===============================
# INPUT USER
# ===============================

input_harga = st.text_area(
    "Masukkan harga barang",
    placeholder="Contoh: 12000, 45000, 8000, 23000"
)

algoritma = st.radio(
    "Pilih Algoritma",
    ("Bubble Sort (Iteratif)", "Merge Sort (Rekursif)", "Bandingkan Keduanya")
)

# ===============================
# PROSES SORTING
# ===============================

if st.button("Proses Sorting"):

    try:
        # Konversi input ke list integer
        data = [int(x.strip()) for x in input_harga.split(",") if x.strip()]

        if len(data) < 3:
            st.warning("Masukkan minimal 3 harga barang.")
        else:
            st.subheader("Data Sebelum Diurutkan")
            st.write(data)

            waktu = {}
            hasil = {}

            # Bubble Sort
            start = time.perf_counter()
            hasil["Bubble Sort"] = bubble_sort(data)
            end = time.perf_counter()
            waktu["Bubble Sort"] = (end - start) * 1000

            # Merge Sort
            start = time.perf_counter()
            hasil["Merge Sort"] = merge_sort(data)
            end = time.perf_counter()
            waktu["Merge Sort"] = (end - start) * 1000

            st.subheader("✅ Hasil Pengurutan")

            if algoritma == "Bubble Sort (Iteratif)":
                st.write("Bubble Sort Result:")
                st.write(hasil["Bubble Sort"])
                st.write(f"⏱ Waktu Eksekusi: {waktu['Bubble Sort']:.4f} ms")
                st.write("📌 Kompleksitas: O(n²)")

            elif algoritma == "Merge Sort (Rekursif)":
                st.write("Merge Sort Result:")
                st.write(hasil["Merge Sort"])
                st.write(f"⏱ Waktu Eksekusi: {waktu['Merge Sort']:.4f} ms")
                st.write("📌 Kompleksitas: O(n log n)")

            else:
                st.write("🔍 Perbandingan Algoritma")
                st.write(f"Bubble Sort: {waktu['Bubble Sort']:.4f} ms → O(n²)")
                st.write(f"Merge Sort: {waktu['Merge Sort']:.4f} ms → O(n log n)")

                # ===============================
                # GRAFIK
                # ===============================
                st.subheader("📈 Grafik Perbandingan Running Time")

                labels = ["Bubble Sort", "Merge Sort"]
                values = [waktu["Bubble Sort"], waktu["Merge Sort"]]

                fig, ax = plt.subplots()
                ax.bar(labels, values)
                ax.set_ylabel("Waktu (ms)")
                ax.set_title("Perbandingan Waktu Eksekusi")

                st.pyplot(fig)

    except ValueError:
        st.error("Input tidak valid! Pastikan hanya angka dan dipisahkan dengan koma.")

# ===============================
# KESIMPULAN
# ===============================

st.subheader("Kesimpulan")
st.write("""
- Bubble Sort menggunakan pendekatan iteratif dengan kompleksitas O(n²).
- Merge Sort menggunakan pendekatan rekursif dengan kompleksitas O(n log n).
- Algoritma rekursif lebih efisien untuk data berukuran besar.
""")
