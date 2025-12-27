import streamlit as st
import time
import matplotlib.pyplot as plt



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



st.title("📊 Analisis Kompleksitas Algoritma")
st.subheader("Pengurutan Daftar Harga Barang")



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



input_harga = st.text_area(
    "Masukkan harga barang",
    placeholder="Contoh: 12000, 45000, 8000, 23000"
)

algoritma = st.radio(
    "Pilih Algoritma",
    ("Bubble Sort (Iteratif)", "Merge Sort (Rekursif)", "Bandingkan Keduanya")
)


if st.button("Proses Sorting"):

    try:
        data = [int(x.strip()) for x in input_harga.split(",") if x.strip()]

        if len(data) < 3:
            st.warning("Masukkan minimal 3 harga barang.")
        else:
            st.subheader("📋 Data Sebelum Diurutkan")
            st.write(data)
            
            st.info(f"Jumlah data: {len(data)} harga barang")

            waktu = {}
            hasil = {}

            start = time.perf_counter()
            hasil["Bubble Sort"] = bubble_sort(data)
            end = time.perf_counter()
            waktu["Bubble Sort"] = (end - start) * 1000

            start = time.perf_counter()
            hasil["Merge Sort"] = merge_sort(data)
            end = time.perf_counter()
            waktu["Merge Sort"] = (end - start) * 1000

            st.subheader("✅ Hasil Pengurutan")

            if algoritma == "Bubble Sort (Iteratif)":
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**📊 Data Setelah Diurutkan:**")
                    st.write(hasil["Bubble Sort"])
                
                with col2:
                    st.markdown("**📈 Performa Algoritma:**")
                    st.write(f"⏱ **Waktu Eksekusi:** {waktu['Bubble Sort']:.4f} ms")
                    st.write("🎯 **Kompleksitas:** O(n²)")
                    st.write("🔄 **Pendekatan:** Iteratif")

            elif algoritma == "Merge Sort (Rekursif)":
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**📊 Data Setelah Diurutkan:**")
                    st.write(hasil["Merge Sort"])
                
                with col2:
                    st.markdown("**📈 Performa Algoritma:**")
                    st.write(f"⏱ **Waktu Eksekusi:** {waktu['Merge Sort']:.4f} ms")
                    st.write("🎯 **Kompleksitas:** O(n log n)")
                    st.write("🔄 **Pendekatan:** Rekursif")

            else:
                st.subheader("🔍 Perbandingan Lengkap Algoritma")
                
                # Tampilkan data hasil sorting untuk kedua algoritma
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("### Bubble Sort (Iteratif)")
                    st.write("**Data Terurut:**")
                    st.write(hasil["Bubble Sort"])
                    st.write(f"⏱ **Waktu:** {waktu['Bubble Sort']:.4f} ms")
                    st.write("🎯 **Kompleksitas:** O(n²)")
                    
                with col2:
                    st.markdown("### Merge Sort (Rekursif)")
                    st.write("**Data Terurut:**")
                    st.write(hasil["Merge Sort"])
                    st.write(f"⏱ **Waktu:** {waktu['Merge Sort']:.4f} ms")
                    st.write("🎯 **Kompleksitas:** O(n log n)")
                
                st.subheader("📊 Analisis Perbandingan")
                
                selisih_waktu = abs(waktu["Bubble Sort"] - waktu["Merge Sort"])
                persentase_perbedaan = (selisih_waktu / min(waktu["Bubble Sort"], waktu["Merge Sort"])) * 100
                
                if waktu["Merge Sort"] < waktu["Bubble Sort"]:
                    algoritma_cepat = "Merge Sort"
                    persentase = ((waktu["Bubble Sort"] - waktu["Merge Sort"]) / waktu["Bubble Sort"]) * 100
                    st.success(f"✅ **Merge Sort lebih cepat {persentase:.1f}% dibanding Bubble Sort**")
                else:
                    algoritma_cepat = "Bubble Sort"
                    persentase = ((waktu["Merge Sort"] - waktu["Bubble Sort"]) / waktu["Merge Sort"]) * 100
                    st.warning(f"⚠️ **Bubble Sort lebih cepat {persentase:.1f}% dibanding Merge Sort** (ini tidak biasa untuk data besar)")
                
                st.write(f"**Selisih waktu:** {selisih_waktu:.4f} ms")
                st.write(f"**Persentase perbedaan:** {persentase_perbedaan:.1f}%")
                
                if hasil["Bubble Sort"] == hasil["Merge Sort"]:
                    st.success("✅ Kedua algoritma menghasilkan data terurut yang sama!")
                else:
                    st.error("❌ Terdapat perbedaan hasil antara kedua algoritma!")

                st.subheader("📈 Grafik Perbandingan Running Time")
                
                algoritma_list = ["Bubble Sort", "Merge Sort"]
                waktu_list = [waktu["Bubble Sort"], waktu["Merge Sort"]]
                
                fig, ax = plt.subplots(figsize=(10, 6))
                
                colors = ['#FF6B6B', '#4ECDC4']
                
                ax.plot(algoritma_list, waktu_list, 
                       marker='o', 
                       linewidth=2.5, 
                       markersize=10,
                       color=colors[0])
                
                for i, (algo, w) in enumerate(zip(algoritma_list, waktu_list)):

                    ax.scatter(algoritma_list[i], waktu_list[i], 
                              s=120,
                              color=colors[i],
                              zorder=5)
                    
                    ax.text(i, w + max(waktu_list)*0.02, f'{w:.2f} ms', 
                           ha='center', fontweight='bold', fontsize=10,
                           bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))
                
                ax.set_ylabel("Waktu Eksekusi (ms)", fontsize=12)
                ax.set_xlabel("Algoritma Sorting", fontsize=12)
                ax.set_title("Perbandingan Waktu Eksekusi Algoritma", fontsize=14, fontweight='bold')
                
                ax.grid(True, alpha=0.3, linestyle='--')
                
                ax.set_ylim(0, max(waktu_list) * 1.15)
                
                st.pyplot(fig)
                
                st.subheader("📋 Ringkasan Hasil")
                summary_data = {
                    "Algoritma": ["Bubble Sort", "Merge Sort"],
                    "Data Terurut": [str(hasil["Bubble Sort"]), str(hasil["Merge Sort"])],
                    "Waktu (ms)": [f"{waktu['Bubble Sort']:.4f}", f"{waktu['Merge Sort']:.4f}"],
                    "Kompleksitas": ["O(n²)", "O(n log n)"],
                    "Pendekatan": ["Iteratif", "Rekursif"]
                }
                
                st.table(summary_data)
                
                st.subheader("🎯 Kesimpulan dari Hasil Percobaan")
                
                kesimpulan_text = f"""
                ### 📊 **Hasil Analisis untuk {len(data)} Data:**
                
                **1. Performa Waktu Eksekusi:**
                - **Bubble Sort:** {waktu['Bubble Sort']:.4f} ms
                - **Merge Sort:** {waktu['Merge Sort']:.4f} ms
                - **Algoritma tercepat:** {algoritma_cepat} ({persentase:.1f}% lebih cepat)
                
                **2. Karakteristik Algoritma:**
                - **Bubble Sort:** Pendekatan iteratif dengan kompleksitas **O(n²)**
                - **Merge Sort:** Pendekatan rekursif dengan kompleksitas **O(n log n)**
                
                **3. Hasil Sorting:**
                """
                
                if hasil["Bubble Sort"] == hasil["Merge Sort"]:
                    kesimpulan_text += "- ✅ Kedua algoritma menghasilkan urutan yang sama (konsisten)\n"
                else:
                    kesimpulan_text += "- ❌ Terdapat perbedaan hasil antara kedua algoritma\n"
                
                kesimpulan_text += f"""
                **4. Rekomendasi Berdasarkan Jumlah Data ({len(data)} elemen):**
                """
                
                if len(data) <= 10:
                    kesimpulan_text += "- Untuk data kecil seperti ini, Bubble Sort dapat dipertimbangkan karena kesederhanaannya\n"
                elif 10 < len(data) <= 50:
                    kesimpulan_text += "- Untuk data ukuran sedang, Merge Sort mulai menunjukkan keunggulannya\n"
                else:
                    kesimpulan_text += "- Untuk data berukuran besar, Merge Sort jelas lebih efisien\n"
                
                kesimpulan_text += """
                **5. Implikasi Praktis:**
                - **Merge Sort** lebih cocok untuk sistem dengan data besar (toko, e-commerce, dll)
                - **Bubble Sort** cocok untuk data kecil atau pembelajaran konsep sorting
                - Kompleksitas algoritma berpengaruh signifikan pada waktu eksekusi
                """
                
                st.markdown(kesimpulan_text)
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Perbedaan Waktu", f"{selisih_waktu:.4f} ms")
                
                with col2:
                    st.metric("Persentase Perbedaan", f"{persentase_perbedaan:.1f}%")
                
                with col3:
                    st.metric("Algoritma Tercepat", algoritma_cepat)

    except ValueError:
        st.error("Input tidak valid! Pastikan hanya angka dan dipisahkan dengan koma.")



st.markdown("---")
st.caption("""
**Aplikasi Analisis Kompleksitas Algoritma** | 
Bubble Sort vs Merge Sort | 
© 2024 - Studi Kasus: Pengurutan Daftar Harga Barang
""")