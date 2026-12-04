import streamlit as st
import pandas as pd

# Pengaturan Halaman
st.set_page_config(page_title="WargaSigap - RT 04 / RW 02", page_icon="🤝", layout="centered")

# CSS Kustom untuk tampilan modern, ramah warga, dan mobile-friendly
st.markdown("""
    <style>
    .header-box {
        background: linear-gradient(135deg, #0d47a1, #1976d2);
        padding: 20px;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 15px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.12);
    }
    .badge-info {
        background-color: #e3f2fd;
        color: #0d47a1;
        padding: 8px 12px;
        border-radius: 8px;
        font-size: 13px;
        margin-bottom: 15px;
        border-left: 4px solid #1976d2;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Header Aplikasi
st.markdown("""
    <div class="header-box">
        <h2 style="margin:0;">🤝 WargaSigap</h2>
        <p style="margin:5px 0 0 0; font-size:14px;">Koordinasi & Gotong Royong Lingkungan RT 04 / RW 02</p>
    </div>
""", unsafe_allow_html=True)

# Info Tata Kelola & Inklusivitas
st.markdown("""
    <div class="badge-info">
        ℹ️ <b>Dikelola Pengurus RT & Karang Taruna.</b> Info penting juga dicetak di Papan Pengumuman Pos Ronda untuk warga tanpa smartphone.
    </div>
""", unsafe_allow_html=True)

# Navigasi 4 Fitur Utama WargaSigap
tab1, tab2, tab3, tab4 = st.tabs([
    "📅 Jadwal & Peran",
    "🚨 Lapor Lingkungan",
    "💡 Usulan Warga",
    "💰 Kas & Iuran"
])

# ==============================================================================
# TAB 1: BERANDA & JADWAL GOTONG ROYONG (PILIH PERAN)
# ==============================================================================
with tab1:
    st.subheader("Jadwal Kegiatan Terdekat")
    st.caption("Bukan pengganti tatap muka, melainkan alat bantu agar koordinasi gotong royong lebih rapi dan merata.")

    # Kartu Kegiatan 1
    with st.container(border=True):
        st.markdown("### 🧹 Kerja Bakti Saluran Air & Pemangkasan Pohon")
        st.write("📍 **Lokasi:** Sepanjang Gang Melati s/d Pos Ronda RT 04")
        st.write("🗓️ **Waktu:** Minggu, 6 Desember 2026 | Pukul 07.00 WIB")
        
        st.markdown("**Pilih Peran Kontribusi Anda:** *(Yang berhalangan kerja fisik tetap bisa berpartisipasi)*")
        nama_warga = st.text_input("Nama / No. Rumah Anda", placeholder="Contoh: Pak Budi (No. 12)", key="nama_kb")
        peran = st.radio(
            "Saya siap berkontribusi di bagian:",
            [
                "💪 Tenaga Fisik (Bersih-bersih & angkut sampah)",
                "☕ Konsumsi (Sediakan air minum, gorengan, atau teh)",
                "🛠️ Pinjamkan Alat (Cangkul, sapu lidi, gerobak dorong, tangga)",
                "📣 Dokumentasi & Publikasi (Karang Taruna)"
            ],
            key="peran_kb"
        )
        
        if st.button("Konfirmasi Kehadiran & Peran", type="primary", key="btn_kb"):
            if nama_warga:
                st.success(f"Terima kasih **{nama_warga}**! Anda tercatat pada peran: **{peran}**.")
            else:
                st.warning("Silakan isi Nama / Nomor Rumah terlebih dahulu.")

        # Rekap Partisipasi Sementara
        with st.expander("Lihat Rekap Partisipasi Warga Sementara (18 Warga Terdaftar)"):
            st.write("- **Tenaga Fisik:** 9 Warga (Pak RT, Mas Geral, Pak Hendra, dll.)")
            st.write("- **Konsumsi:** 5 Warga (Bu Rina, Bu Siti, Bu Dewi, dll.)")
            st.write("- **Alat:** 4 Warga (Pak Bambang - *Gerobak*, Pak Joko - *Tangga*, dll.)")

    # Kartu Kegiatan 2
    with st.container(border=True):
        st.markdown("### 🗣️ Rapat Rutin & Musyawarah Warga RT 04")
        st.write("📍 **Lokasi:** Rumah Bapak Ketua RT (No. 01)")
        st.write("🗓️ **Waktu:** Sabtu, 12 Desember 2026 | Pukul 19.30 WIB")
        st.info("Agenda: Pembahasan keamanan lingkungan & realisasi usulan teratas dari tab Usulan Warga.")

# ==============================================================================
# TAB 2: LAPOR MASALAH LINGKUNGAN & PANTAU STATUS
# ==============================================================================
with tab2:
    st.subheader("🚨 Lapor & Pantau Masalah Lingkungan")
    st.write("Laporkan kendala fasilitas lingkungan dengan bukti foto & lokasi agar tindak lanjutnya jelas.")

    with st.expander("➕ Buat Laporan Baru", expanded=True):
        with st.form("form_lapor"):
            kategori = st.selectbox("Kategori Masalah", [
                "💡 Lampu Penerangan Jalan (PJU) Mati",
                "🌊 Selokan / Drainase Mampet",
                "🛣️ Jalan Berlubang / Rusak",
                "🗑️ Penumpukan Sampah Liar",
                "🔒 Keamanan / Fasilitas Pos Ronda"
            ])
            lokasi_lapor = st.text_input("Detail Lokasi", placeholder="Contoh: Depan rumah No. 18 / Pertigaan Gang Mawar")
            deskripsi = st.text_area("Keterangan Singkat", placeholder="Jelaskan kondisi masalahnya...")
            foto = st.file_uploader("Unggah Foto Kondisi Lapangan", type=["jpg", "jpeg", "png"])
            
            if st.form_submit_button("Kirim Laporan ke Pengurus RT"):
                if lokasi_lapor:
                    st.success("✅ Laporan berhasil diterbitkan! Pengurus RT & Karang Taruna telah menerima notifikasi.")
                else:
                    st.error("⚠️ Mohon isi detail lokasi kejadian.")

    st.divider()
    st.markdown("### 📋 Daftar Laporan Warga & Status Tindak Lanjut")
    
    laporan_list = [
        {"masalah": "Lampu Jalan Mati di Pertigaan Blok B", "pelapor": "Warga Blok B", "tanggal": "2 Des 2026", "status": "🟢 Selesai Diperbaiki", "ket": "Sudah diganti lampu LED baru oleh tim teknis RT."},
        {"masalah": "Selokan Mampet Tertutup Endapan Lumpur", "pelapor": "Bu Ratna", "tanggal": "3 Des 2026", "status": "🟡 Sedang Diproses", "ket": "Dijadwalkan masuk prioritas Kerja Bakti Minggu ini."},
        {"masalah": "Tutup Gorong-gorong Besi Retak", "pelapor": "Mas Irsyad", "tanggal": "4 Des 2026", "status": "🔴 Menunggu Pengecekan", "ket": "Baru dilaporkan, pengurus segera survei lokasi."}
    ]

    for item in laporan_list:
        with st.container(border=True):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"**{item['masalah']}**")
                st.caption(f"Dilaporkan oleh {item['pelapor']} • {item['tanggal']}")
            with col2:
                st.markdown(f"**{item['status']}**")
            st.write(f"ℹ️ *Tindak lanjut:* {item['ket']}")

# ==============================================================================
# TAB 3: USULAN WARGA (PRA-MUSYAWARAH)
# ==============================================================================
with tab3:
    st.subheader("💡 Kotak Usulan & Aspirasi Warga")
    st.write("Sampaikan ide untuk kemajuan RT/RW dan dukung ide warga lain sebelum dibahas di musyawarah tatap muka.")

    # Form Tambah Usulan
    with st.form("form_usulan"):
        judul_ide = st.text_input("Judul Ide / Usulan Anda", placeholder="Contoh: Pengadaan Cermin Cembung di Tikungan Gang")
        alasan_ide = st.text_area("Manfaat untuk Lingkungan", placeholder="Jelaskan mengapa ide ini penting...")
        if st.form_submit_button("Kirim Usulan"):
            if judul_ide:
                st.success("🎉 Usulan Anda berhasil ditambahkan ke daftar diskusi warga!")

    st.divider()
    st.markdown("### 🗳️ Usulan Warga yang Sedang Dibahas")

    # Simulasi Voting Sederhana dengan Session State
    if "vote1" not in st.session_state:
        st.session_state.vote1 = 24
    if "vote2" not in st.session_state:
        st.session_state.vote2 = 19

    with st.container(border=True):
        st.markdown("**1. Pemasangan Cermin Cembung di Tikungan Dekat Pos Ronda**")
        st.write("Agar pengendara motor tidak kaget saat berpapasan di tikungan sempit.")
        col_a, col_b = st.columns([3, 1])
        with col_a:
            st.caption("Pengusul: Pak Adi • Status: Masuk Agenda Rapat Sabtu")
        with col_b:
            if st.button(f"👍 Dukung ({st.session_state.vote1})", key="v1"):
                st.session_state.vote1 += 1
                st.rerun()

    with st.container(border=True):
        st.markdown("**2. Bank Sampah Anorganik Dikelola Karang Taruna**")
        st.write("Pemilahan botol plastik & kardus warga setiap 2 minggu sekali untuk menambah kas pemuda.")
        col_c, col_d = st.columns([3, 1])
        with col_c:
            st.caption("Pengusul: Aisyah (Karang Taruna) • Status: Diskusi Warga")
        with col_d:
            if st.button(f"👍 Dukung ({st.session_state.vote2})", key="v2"):
                st.session_state.vote2 += 1
                st.rerun()

# ==============================================================================
# TAB 4: IURAN WARGA & TRANSPARANSI KAS (PRIVASI TERJAGA)
# ==============================================================================
with tab4:
    st.subheader("💰 Iuran Warga & Transparansi Kas RT")
    
    # Bagian 1: Status Pribadi Warga (Privasi terjaga)
    with st.container(border=True):
        st.markdown("### 👤 Status Iuran Pribadi Anda (No. Rumah: 14)")
        st.caption("🔒 *Privasi Terjaga: Status pembayaran dan tunggakan hanya dapat dilihat oleh masing-masing warga dan Bendahara RT.*")
        
        col_i1, col_i2 = st.columns(2)
        with col_i1:
            st.metric("Iuran Kebersihan & Keamanan", "Rp 25.000", "Bulan Desember 2026")
        with col_i2:
            st.metric("Status Pembayaran", "BELUM LUNAS", delta="- Jatuh tempo 10 Des", delta_color="inverse")
            
        metode = st.selectbox("Pilih Metode Pembayaran:", ["QRIS Kas RT 04 (Otomatis Terverifikasi)", "Tunai Langsung ke Bendahara RT"])
        if st.button("Bayar / Konfirmasi Iuran", type="primary"):
            if "QRIS" in metode:
                st.info("📱 **Kode QRIS Kas RT 04** ditampilkan (Simulasi). Setelah transfer, status Anda otomatis berubah menjadi **LUNAS**.")
            else:
                st.success("✅ Permintaan bayar tunai dicatat. Silakan serahkan ke Bendahara RT (Bu Endang - No. 05) untuk validasi.")

    st.divider()

    # Bagian 2: Transparansi Kas Umum (Terbuka untuk seluruh warga)
    st.markdown("### 📊 Laporan Kas Terbuka RT 04 (Desember 2026)")
    st.write("Seluruh warga dapat memantau arus keluar-masuk kas RT secara transparan:")

    c1, c2, c3 = st.columns(3)
    c1.metric("Saldo Awal", "Rp 4.250.000")
    c2.metric("Pemasukan", "+ Rp 1.125.000")
    c3.metric("Pengeluaran", "- Rp 480.000")

    df_kas = pd.DataFrame({
        "Tanggal": ["01 Des 2026", "02 Des 2026", "03 Des 2026", "04 Des 2026"],
        "Keterangan Transaksi": [
            "Akumulasi Iuran Warga Minggu ke-1 (45 KK)",
            "Pembelian 3 Unit Lampu LED Jalan & Kabel",
            "Konsumsi Rapat Koordinasi Pengurus & Karang Taruna",
            "Iuran Kas Sosial / Dana Duka Warga"
        ],
        "Jenis": ["Pemasukan", "Pengeluaran", "Pengeluaran", "Pemasukan"],
        "Nominal": ["Rp 1.125.000", "Rp 330.000", "Rp 150.000", "Rp 450.000"]
    })
    st.dataframe(df_kas, use_container_width=True, hide_index=True)