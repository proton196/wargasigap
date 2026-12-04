import streamlit as st
import pandas as pd

# Pengaturan Halaman
st.set_page_config(page_title="WargaSigap - RT 04 / RW 02", page_icon="https://img.icons8.com/fluency/48/community-grants.png", layout="centered")

# CSS Kustom
st.markdown("""
    <style>
    .header-box {
        background: linear-gradient(135deg, #0d47a1, #1976d2);
        padding: 20px;
        border-radius: 15px;
        color: white;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 15px;
        margin-bottom: 15px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.12);
    }
    .menu-card {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 10px;
    }
    .badge-info {
        background-color: #e3f2fd;
        color: #0d47a1;
        padding: 10px 14px;
        border-radius: 8px;
        font-size: 13px;
        margin-bottom: 15px;
        border-left: 4px solid #1976d2;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# Inisialisasi Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_data" not in st.session_state:
    st.session_state.user_data = {}
if "registered_users" not in st.session_state:
    st.session_state.registered_users = {
        "08123456789": {
            "nama": "Pak Budi Santoso",
            "no_rumah": "Blok A No. 12",
            "status": "Kepala Keluarga / Warga",
            "pin": "1234"
        }
    }

# Header Aplikasi dengan Logo Gambar Asli
st.markdown("""
    <div class="header-box">
        <img src="https://img.icons8.com/fluency/96/neighborhood.png" width="60">
        <div style="text-align: left;">
            <h2 style="margin:0; color:white;">WargaSigap</h2>
            <p style="margin:3px 0 0 0; font-size:14px;">Koordinasi & Gotong Royong RT 04 / RW 02</p>
        </div>
    </div>
""", unsafe_allow_html=True)

# ==============================================================================
# HALAMAN GERBANG: PENDAFTARAN & LOGIN
# ==============================================================================
if not st.session_state.logged_in:
    st.info("Silakan daftar atau masuk menggunakan Nomor WhatsApp Anda agar data lingkungan & iuran tetap aman.")
    
    tab_daftar, tab_masuk = st.tabs(["Daftar Warga Baru", "Masuk (Sudah Terdaftar)"])
    
    with tab_daftar:
        col_ic1, col_ic2 = st.columns([1, 6])
        with col_ic1:
            st.image("https://img.icons8.com/fluency/96/add-user-group-man-man.png", width=55)
        with col_ic2:
            st.subheader("Pendaftaran Akun Warga RT 04")
            
        with st.form("form_registrasi"):
            reg_nama = st.text_input("Nama Lengkap Sesuai KTP", placeholder="Contoh: Arya Bimo Sulistyo")
            reg_rumah = st.text_input("Alamat / Nomor Rumah", placeholder="Contoh: Gang Melati No. 08")
            reg_wa = st.text_input("Nomor WhatsApp Aktif", placeholder="Contoh: 081298765432")
            reg_status = st.selectbox("Peran di Lingkungan", [
                "Warga / Kepala Keluarga",
                "Anggota Keluarga (Ibu / Pemuda)",
                "Karang Taruna (Tim Admin & Dokumentasi)",
                "Pengurus RT / RW"
            ])
            reg_pin = st.text_input("Buat PIN Keamanan (4 Angka)", type="password", max_chars=4, placeholder="****")
            
            submit_reg = st.form_submit_button("Daftar & Masuk ke Aplikasi", type="primary")
            if submit_reg:
                if reg_nama and reg_rumah and reg_wa and len(reg_pin) == 4:
                    new_user = {"nama": reg_nama, "no_rumah": reg_rumah, "status": reg_status, "pin": reg_pin}
                    st.session_state.registered_users[reg_wa] = new_user
                    st.session_state.user_data = new_user
                    st.session_state.logged_in = True
                    st.rerun()
                else:
                    st.error("Mohon lengkapi semua data dan pastikan PIN terdiri dari 4 angka.")

    with tab_masuk:
        col_lg1, col_lg2 = st.columns([1, 6])
        with col_lg1:
            st.image("https://img.icons8.com/fluency/96/login-rounded-right.png", width=55)
        with col_lg2:
            st.subheader("Masuk ke WargaSigap")
            
        with st.form("form_login"):
            login_wa = st.text_input("Nomor WhatsApp", value="08123456789")
            login_pin = st.text_input("PIN (4 Angka)", type="password", value="1234")
            submit_login = st.form_submit_button("Masuk Sekarang", type="primary")
            if submit_login:
                users = st.session_state.registered_users
                if login_wa in users and users[login_wa]["pin"] == login_pin:
                    st.session_state.user_data = users[login_wa]
                    st.session_state.logged_in = True
                    st.rerun()
                else:
                    st.error("Nomor WhatsApp belum terdaftar atau PIN salah.")

# ==============================================================================
# HALAMAN UTAMA APLIKASI
# ==============================================================================
else:
    user = st.session_state.user_data
    
    # Profil Warga dengan Avatar Gambar
    col_av, col_prof, col_out = st.columns([1, 4, 1.5])
    with col_av:
        st.image("https://img.icons8.com/fluency/96/user-male-circle.png", width=50)
    with col_prof:
        st.markdown(f"**{user['nama']}** ({user['no_rumah']})  \n*{user['status']}*")
    with col_out:
        if st.button("Keluar"):
            st.session_state.logged_in = False
            st.session_state.user_data = {}
            st.rerun()

    st.markdown("""
        <div class="badge-info">
            <img src="https://img.icons8.com/fluency/48/megaphone.png" width="28">
            <span><b>Dikelola Pengurus RT & Karang Taruna.</b> Info penting juga dicetak di Papan Pengumuman Pos Ronda untuk warga tanpa smartphone.</span>
        </div>
    """, unsafe_allow_html=True)

    # Navigasi Menu
    tab1, tab2, tab3, tab4 = st.tabs([
        "Jadwal & Peran",
        "Lapor Lingkungan",
        "Usulan Warga",
        "Kas & Iuran"
    ])

    # ---------------- TAB 1: JADWAL & GOTONG ROYONG ----------------
    with tab1:
        c_h1, c_h2 = st.columns([1, 7])
        with c_h1:
            st.image("https://img.icons8.com/fluency/96/calendar--v1.png", width=48)
        with c_h2:
            st.subheader("Jadwal Kegiatan Terdekat")

        with st.container(border=True):
            col_kb1, col_kb2 = st.columns([1, 5])
            with col_kb1:
                st.image("https://img.icons8.com/fluency/96/broom.png", width=60)
            with col_kb2:
                st.markdown("#### Kerja Bakti Saluran Air & Pangkas Pohon")
                st.caption("Lokasi: Gang Melati s/d Pos Ronda | Minggu, 6 Des 2026 (07.00 WIB)")
            
            st.markdown(f"**Pilih Peran Kontribusi ({user['nama']}):**")
            peran = st.radio(
                "Saya siap berkontribusi di bagian:",
                [
                    "Tenaga Fisik (Bersih-bersih & angkut sampah)",
                    "Konsumsi (Sediakan air minum, gorengan, atau teh)",
                    "Pinjamkan Alat (Cangkul, sapu lidi, gerobak dorong, tangga)",
                    "Dokumentasi & Publikasi (Karang Taruna)"
                ],
                key="peran_kb"
            )
            if st.button("Konfirmasi Kehadiran & Peran", type="primary", key="btn_kb"):
                st.success(f"Terima kasih **{user['nama']}**! Anda tercatat pada peran: **{peran}**.")

        with st.container(border=True):
            col_rp1, col_rp2 = st.columns([1, 5])
            with col_rp1:
                st.image("https://img.icons8.com/fluency/96/conference-call.png", width=60)
            with col_rp2:
                st.markdown("#### Rapat Rutin & Musyawarah Warga RT 04")
                st.caption("Lokasi: Rumah Ketua RT | Sabtu, 12 Des 2026 (19.30 WIB)")

    # ---------------- TAB 2: LAPOR LINGKUNGAN ----------------
    with tab2:
        c_l1, c_l2 = st.columns([1, 7])
        with c_l1:
            st.image("https://img.icons8.com/fluency/96/siren.png", width=48)
        with c_l2:
            st.subheader("Lapor & Pantau Masalah Lingkungan")

        with st.expander("Buat Laporan Baru", expanded=True):
            with st.form("form_lapor"):
                kategori = st.selectbox("Kategori Masalah", [
                    "Lampu Penerangan Jalan (PJU) Mati",
                    "Selokan / Drainase Mampet",
                    "Jalan Berlubang / Rusak",
                    "Penumpukan Sampah Liar"
                ])
                lokasi_lapor = st.text_input("Detail Lokasi", placeholder="Contoh: Depan rumah No. 18")
                deskripsi = st.text_area("Keterangan Singkat")
                foto = st.file_uploader("Unggah Foto Kondisi Lapangan", type=["jpg", "jpeg", "png"])
                if st.form_submit_button("Kirim Laporan ke Pengurus RT"):
                    if lokasi_lapor:
                        st.success(f"Laporan atas nama **{user['nama']}** berhasil diterbitkan!")
                    else:
                        st.error("Mohon isi detail lokasi kejadian.")

        st.markdown("#### Status Laporan Warga")
        with st.container(border=True):
            cl1, cl2 = st.columns([1, 6])
            with cl1:
                st.image("https://img.icons8.com/fluency/96/street-light.png", width=45)
            with cl2:
                st.markdown("**Lampu Jalan Mati di Pertigaan Blok B** — `Selesai Diperbaiki`")
                st.caption("Sudah diganti lampu LED baru oleh tim teknis RT.")

    # ---------------- TAB 3: USULAN WARGA ----------------
    with tab3:
        c_u1, c_u2 = st.columns([1, 7])
        with c_u1:
            st.image("https://img.icons8.com/fluency/96/idea.png", width=48)
        with c_u2:
            st.subheader("Kotak Usulan & Aspirasi Warga")

        with st.form("form_usulan"):
            judul_ide = st.text_input("Judul Ide / Usulan Anda")
            alasan_ide = st.text_area("Manfaat untuk Lingkungan")
            if st.form_submit_button("Kirim Usulan"):
                if judul_ide:
                    st.success(f"Usulan dari **{user['nama']}** berhasil ditambahkan!")

        if "vote1" not in st.session_state:
            st.session_state.vote1 = 24

        with st.container(border=True):
            cu1, cu2, cu3 = st.columns([1, 4, 2])
            with cu1:
                st.image("https://img.icons8.com/fluency/96/road-mirror.png", width=45)
            with cu2:
                st.markdown("**Pemasangan Cermin Cembung Tikungan**")
                st.caption("Pengusul: Pak Adi • Masuk Agenda Rapat")
            with cu3:
                if st.button(f"Dukung ({st.session_state.vote1})", key="v1"):
                    st.session_state.vote1 += 1
                    st.rerun()

    # ---------------- TAB 4: KAS & IURAN ----------------
    with tab4:
        c_k1, c_k2 = st.columns([1, 7])
        with c_k1:
            st.image("https://img.icons8.com/fluency/96/money-bag.png", width=48)
        with c_k2:
            st.subheader("Iuran Warga & Transparansi Kas RT")

        with st.container(border=True):
            st.markdown(f"**Status Iuran Pribadi: {user['nama']} ({user['no_rumah']})**")
            st.caption("Privasi Terjaga: Status tunggakan hanya dilihat masing-masing warga & Bendahara RT.")
            
            col_i1, col_i2 = st.columns(2)
            col_i1.metric("Iuran Desember 2026", "Rp 25.000")
            col_i2.metric("Status", "BELUM LUNAS", delta="- Jatuh tempo 10 Des", delta_color="inverse")
                
            metode = st.selectbox("Metode Pembayaran:", ["QRIS Kas RT 04", "Tunai ke Bendahara RT"])
            if st.button("Bayar / Konfirmasi Iuran", type="primary"):
                if "QRIS" in metode:
                    st.image("https://img.icons8.com/fluency/144/qr-code.png", width=120, caption="Scan QRIS Kas RT 04")
                else:
                    st.success("Permintaan bayar tunai dicatat. Silakan serahkan ke Bendahara RT.")

        st.markdown("#### Laporan Kas Terbuka RT 04")
        c1, c2, c3 = st.columns(3)
        c1.metric("Saldo Awal", "Rp 4.250.000")
        c2.metric("Pemasukan", "+ Rp 1.125.000")
        c3.metric("Pengeluaran", "- Rp 480.000")
