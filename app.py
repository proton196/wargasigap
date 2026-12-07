import streamlit as st
import pandas as pd

# Pengaturan Halaman
st.set_page_config(
    page_title="WargaSigap - Glassy Dashboard",
    page_icon="https://img.icons8.com/fluency/48/neighborhood.png",
    layout="wide"
)

# ==============================================================================
# CSS KUSTOM: GLASSMORPHISM & WARM TERRACOTTA THEME
# ==============================================================================
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: radial-gradient(circle at 15% 15%, #e8cfc1 0%, #d4a592 35%, #a87b6c 70%, #7d564a 100%);
    color: #2c1e1a;
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}

[data-testid="stSidebar"] {
    background-color: rgba(58, 36, 30, 0.85) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.25);
}
[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

.glass-card {
    background: rgba(255, 248, 245, 0.55);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border-radius: 22px;
    border: 1px solid rgba(255, 255, 255, 0.6);
    padding: 22px;
    box-shadow: 0 8px 32px rgba(45, 25, 18, 0.12);
    margin-bottom: 16px;
}

.hero-coral {
    background: linear-gradient(135deg, rgba(217, 78, 52, 0.92), rgba(196, 56, 34, 0.95));
    border-radius: 22px;
    border: 1px solid rgba(255, 255, 255, 0.35);
    padding: 26px;
    color: white;
    box-shadow: 0 10px 28px rgba(180, 45, 25, 0.28);
    margin-bottom: 16px;
}

.metric-glass {
    background: rgba(255, 250, 248, 0.65);
    border-radius: 20px;
    border: 1px solid rgba(255, 255, 255, 0.7);
    padding: 18px;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.06);
}
.metric-coral {
    background: linear-gradient(135deg, rgba(217, 78, 52, 0.92), rgba(189, 52, 30, 0.96));
    border-radius: 20px;
    border: 1px solid rgba(255, 255, 255, 0.4);
    padding: 18px;
    color: white;
    box-shadow: 0 8px 24px rgba(180, 45, 25, 0.25);
}

.progress-ring {
    width: 110px;
    height: 110px;
    border-radius: 50%;
    background: conic-gradient(#ffffff 0% 76%, rgba(255,255,255,0.25) 76% 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    margin: auto;
}
.progress-inner {
    width: 84px;
    height: 84px;
    border-radius: 50%;
    background: #c94128;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    color: white;
}

.stButton>button {
    width: 100%;
    border-radius: 14px;
    font-weight: 600;
    border: 1px solid rgba(255,255,255,0.6);
    background: rgba(255, 250, 248, 0.75);
    color: #2c1e1a;
    padding: 10px 14px;
    transition: all 0.2s;
}
.stButton>button:hover {
    background: #d94e34;
    color: white;
    border-color: #d94e34;
}
.stButton>button[kind="primary"] {
    background: #d94e34 !important;
    color: white !important;
    border: 1px solid rgba(255,255,255,0.5) !important;
    box-shadow: 0 4px 12px rgba(217, 78, 52, 0.35);
}

.pill-badge {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    background: rgba(255,255,255,0.25);
    color: white;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# Inisialisasi Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_data" not in st.session_state:
    st.session_state.user_data = {}
if "active_menu" not in st.session_state:
    st.session_state.active_menu = "Dashboard Utama"
if "registered_users" not in st.session_state:
    st.session_state.registered_users = {
        "08123456789": {
            "nama": "Pak Budi Santoso",
            "no_rumah": "Blok A No. 12",
            "status": "Kepala Keluarga / Warga",
            "pin": "1234"
        }
    }

# ==============================================================================
# HALAMAN 1: GERBANG PENDAFTARAN & LOGIN
# ==============================================================================
if not st.session_state.logged_in:
    _, col_center, _ = st.columns([1, 2, 1])
    with col_center:
        st.markdown("""
            <div class="hero-coral" style="text-align:center;">
                <img src="https://img.icons8.com/fluency/96/neighborhood.png" width="64">
                <h2 style="margin:8px 0 2px 0; color:white;">WargaSigap</h2>
                <p style="margin:0; font-size:14px; opacity:0.9;">Portal Kelembagaan Dinamis & Gotong Royong RT 04 / RW 02</p>
            </div>
        """, unsafe_allow_html=True)

        tab_daftar, tab_masuk = st.tabs(["Daftar Warga Baru", "Masuk (Sudah Terdaftar)"])

        with tab_daftar:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.subheader("Registrasi Akun Warga")
            with st.form("form_reg"):
                reg_nama = st.text_input("Nama Lengkap Sesuai KTP", placeholder="Contoh: Geraldi Pratama")
                reg_rumah = st.text_input("Alamat / Nomor Rumah", placeholder="Contoh: Gang Melati No. 08")
                reg_wa = st.text_input("Nomor WhatsApp Aktif", placeholder="Contoh: 081298765432")
                reg_status = st.selectbox("Peran di Lingkungan", [
                    "Warga / Kepala Keluarga",
                    "Anggota Keluarga (Ibu / Pemuda)",
                    "Karang Taruna (Tim Admin)",
                    "Pengurus RT / RW"
                ])
                reg_pin = st.text_input("Buat PIN Keamanan (4 Angka)", type="password", max_chars=4)
                if st.form_submit_button("Daftar & Masuk Dashboard"):
                    if reg_nama and reg_rumah and reg_wa and len(reg_pin) == 4:
                        new_user = {"nama": reg_nama, "no_rumah": reg_rumah, "status": reg_status, "pin": reg_pin}
                        st.session_state.registered_users[reg_wa] = new_user
                        st.session_state.user_data = new_user
                        st.session_state.logged_in = True
                        st.rerun()
                    else:
                        st.error("Lengkapi semua data & pastikan PIN 4 angka.")
            st.markdown('</div>', unsafe_allow_html=True)

        with tab_masuk:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.subheader("Masuk ke WargaSigap")
            with st.form("form_login"):
                login_wa = st.text_input("Nomor WhatsApp", value="08123456789")
                login_pin = st.text_input("PIN (4 Angka)", type="password", value="1234")
                if st.form_submit_button("Masuk Sekarang"):
                    users = st.session_state.registered_users
                    if login_wa in users and users[login_wa]["pin"] == login_pin:
                        st.session_state.user_data = users[login_wa]
                        st.session_state.logged_in = True
                        st.rerun()
                    else:
                        st.error("Nomor WA tidak terdaftar atau PIN salah.")
            st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# HALAMAN 2: GLASSY DASHBOARD UTAMA
# ==============================================================================
else:
    user = st.session_state.user_data

    # --- SIDEBAR PROFIL & INFO ---
    with st.sidebar:
        st.markdown("""
            <div style="display:flex; align-items:center; gap:10px; margin-bottom:20px;">
                <img src="https://img.icons8.com/fluency/96/neighborhood.png" width="42">
                <div>
                    <div style="font-weight:bold; font-size:17px;">WargaSigap</div>
                    <div style="font-size:12px; opacity:0.8;">RT 04 / RW 02</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
            <div style="background:rgba(255,255,255,0.12); padding:14px; border-radius:14px; font-size:13px; margin-bottom:15px;">
                <b>{user['nama']}</b><br>
                <span style="opacity:0.85;">{user['no_rumah']}</span><br>
                <span style="color:#ffb4a2; font-size:12px;">{user['status']}</span>
            </div>
        """, unsafe_allow_html=True)

        st.info("Info penting juga dicetak di Papan Pengumuman Pos Ronda untuk warga tanpa smartphone.")

        if st.button("Keluar Akun", key="logout_btn"):
            st.session_state.logged_in = False
            st.session_state.user_data = {}
            st.rerun()

    # --- TOP BAR GREETING ---
    col_top1, col_top2 = st.columns([3, 1.2])
    with col_top1:
        st.markdown(f"""
            <h2 style="margin-bottom:0; color:#2c1e1a;">Selamat Datang, {user['nama']}</h2>
            <p style="color:#4a352f; font-size:14px; margin-top:2px;">Selasa, 8 Desember 2026 • 2 kegiatan lingkungan membutuhkan partisipasi warga.</p>
        """, unsafe_allow_html=True)
    with col_top2:
        st.markdown("""
            <div style="text-align:right; padding-top:10px;">
                <span style="background:rgba(44,30,26,0.85); color:white; padding:8px 16px; border-radius:20px; font-size:12px; font-weight:600;">
                    ● Pengurus & Karang Taruna Aktif
                </span>
            </div>
        """, unsafe_allow_html=True)

    # --- BAR NAVIGASI TOMBOL KACA ---
    nav_items = [
        "Dashboard Utama",
        "Jadwal & Peran Bakti",
        "Lapor Lingkungan",
        "Usulan Musyawarah",
        "Kas & Iuran Warga"
    ]
    nav_cols = st.columns(5)
    for idx, item_name in enumerate(nav_items):
        with nav_cols[idx]:
            btn_type = "primary" if st.session_state.active_menu == item_name else "secondary"
            if st.button(item_name, key=f"nav_{idx}", type=btn_type):
                st.session_state.active_menu = item_name
                st.rerun()

    st.write("")
    menu = st.session_state.active_menu

    # ==========================================================================
    # MENU 1: DASHBOARD UTAMA
    # ==========================================================================
    if menu == "Dashboard Utama":
        col_hero, col_cal = st.columns([1.85, 1])

        with col_hero:
            st.markdown("""
                <div class="hero-coral">
                    <div class="pill-badge">● Gotong Royong Minggu Ini</div>
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <div style="width:65%;">
                            <h2 style="color:white; margin:0 0 8px 0; line-height:1.2;">Lingkungan RT 04 sedang bergerak aktif!</h2>
                            <p style="font-size:13px; opacity:0.9; margin-bottom:18px;">
                                76% target partisipasi kerja bakti & iuran rutin bulan ini telah terpenuhi oleh warga.
                            </p>
                            <div style="display:flex; gap:24px; margin-bottom:10px;">
                                <div>
                                    <div style="font-size:22px; font-weight:bold;">18</div>
                                    <div style="font-size:11px; opacity:0.8;">Warga Ikut Bakti</div>
                                </div>
                                <div>
                                    <div style="font-size:22px; font-weight:bold;">3</div>
                                    <div style="font-size:11px; opacity:0.8;">Laporan Selesai</div>
                                </div>
                                <div>
                                    <div style="font-size:22px; font-weight:bold;">94%</div>
                                    <div style="font-size:11px; opacity:0.8;">Transparansi Kas</div>
                                </div>
                            </div>
                        </div>
                        <div style="width:32%; text-align:center;">
                            <div class="progress-ring">
                                <div class="progress-inner">
                                    <span style="font-size:20px; font-weight:bold;">76%</span>
                                    <span style="font-size:10px; opacity:0.85;">Partisipasi</span>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

        with col_cal:
            st.markdown("""
                <div class="glass-card" style="height:100%;">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                        <div style="display:flex; align-items:center; gap:10px;">
                            <span style="font-size:32px; font-weight:800; color:#2c1e1a;">08</span>
                            <div>
                                <div style="font-weight:bold; font-size:14px;">Selasa</div>
                                <div style="font-size:12px; opacity:0.7;">Desember 2026</div>
                            </div>
                        </div>
                        <span style="background:#d94e34; color:white; padding:4px 10px; border-radius:12px; font-size:11px;">Agenda RT</span>
                    </div>
                    <div style="background:rgba(255,255,255,0.65); padding:10px 12px; border-radius:12px; margin-bottom:8px; border-left:4px solid #d94e34;">
                        <div style="font-size:11px; font-weight:bold; color:#d94e34;">Min, 13 Des • 07:00 WIB</div>
                        <div style="font-size:13px; font-weight:600;">Kerja Bakti Saluran Air</div>
                    </div>
                    <div style="background:rgba(255,255,255,0.65); padding:10px 12px; border-radius:12px; border-left:4px solid #2c1e1a;">
                        <div style="font-size:11px; font-weight:bold; opacity:0.7;">Sab, 19 Des • 19:30 WIB</div>
                        <div style="font-size:13px; font-weight:600;">Musyawarah Usulan Warga</div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

        # 4 KARTU METRIK BAWAH (INTERAKTIF & BISA DIKLIK)
        m1, m2, m3, m4 = st.columns(4)
        
        with m1:
            st.markdown("""
                <div class="metric-glass" style="margin-bottom:8px;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <img src="https://img.icons8.com/fluency/48/conference-call.png" width="28">
                        <span style="background:#d4edda; color:#155724; padding:2px 8px; border-radius:10px; font-size:11px; font-weight:bold;">+12%</span>
                    </div>
                    <div style="font-size:28px; font-weight:800; margin:10px 0 2px 0;">64 KK</div>
                    <div style="font-size:13px; font-weight:600;">Warga Terdaftar</div>
                    <div style="font-size:11px; opacity:0.7;">Termasuk data papan fisik</div>
                </div>
            """, unsafe_allow_html=True)
            if st.button("Lihat Usulan Warga ➔", key="card_btn_1"):
                st.session_state.active_menu = "Usulan Musyawarah"
                st.rerun()

        with m2:
            st.markdown("""
                <div class="metric-glass" style="margin-bottom:8px;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <img src="https://img.icons8.com/fluency/48/siren.png" width="28">
                        <span style="background:#fff3cd; color:#856404; padding:2px 8px; border-radius:10px; font-size:11px; font-weight:bold;">2 Proses</span>
                    </div>
                    <div style="font-size:28px; font-weight:800; margin:10px 0 2px 0;">5 Laporan</div>
                    <div style="font-size:13px; font-weight:600;">Aduan Lingkungan</div>
                    <div style="font-size:11px; opacity:0.7;">3 sudah selesai diperbaiki</div>
                </div>
            """, unsafe_allow_html=True)
            if st.button("Buka Lapor Lingkungan ➔", key="card_btn_2"):
                st.session_state.active_menu = "Lapor Lingkungan"
                st.rerun()

        with m3:
            st.markdown("""
                <div class="metric-coral" style="margin-bottom:8px;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <img src="https://img.icons8.com/fluency/48/money-bag.png" width="28">
                        <span style="background:rgba(255,255,255,0.25); color:white; padding:2px 8px; border-radius:10px; font-size:11px; font-weight:bold;">Terbuka</span>
                    </div>
                    <div style="font-size:28px; font-weight:800; margin:10px 0 2px 0;">Rp 4,89 Jt</div>
                    <div style="font-size:13px; font-weight:600;">Saldo Kas RT 04</div>
                    <div style="font-size:11px; opacity:0.85;">Privasi penunggak terjaga</div>
                </div>
            """, unsafe_allow_html=True)
            if st.button("Cek Kas & Iuran ➔", key="card_btn_3", type="primary"):
                st.session_state.active_menu = "Kas & Iuran Warga"
                st.rerun()

        with m4:
            st.markdown("""
                <div class="metric-glass" style="margin-bottom:8px;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <img src="https://img.icons8.com/fluency/48/idea.png" width="28">
                        <span style="background:#d4edda; color:#155724; padding:2px 8px; border-radius:10px; font-size:11px; font-weight:bold;">Aktif</span>
                    </div>
                    <div style="font-size:28px; font-weight:800; margin:10px 0 2px 0;">98.5%</div>
                    <div style="font-size:13px; font-weight:600;">Partisipasi Gotong Royong</div>
                    <div style="font-size:11px; opacity:0.7;">Tenaga, konsumsi & alat</div>
                </div>
            """, unsafe_allow_html=True)
            if st.button("Pilih Peran Bakti ➔", key="card_btn_4"):
                st.session_state.active_menu = "Jadwal & Peran Bakti"
                st.rerun()

        st.write("")
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### Akses Cepat Koordinasi Warga")
        c_q1, c_q2, c_q3 = st.columns(3)
        with c_q1:
            st.info("**Papan Fisik Pos Ronda:** Info kerja bakti & laporan kas bulanan sudah dicetak untuk warga tanpa smartphone.")
        with c_q2:
            st.success("**Peran Gotong Royong:** Warga bisa memilih kontribusi Tenaga, Konsumsi, atau Pinjam Alat di menu *Jadwal & Peran Bakti*.")
        with c_q3:
            st.warning("**Status Iuran Anda:** Belum Lunas (Desember 2026). Silakan cek menu *Kas & Iuran Warga* untuk bayar via QRIS.")
        st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================================================
    # MENU 2: JADWAL & PILIH PERAN GOTONG ROYONG
    # ==========================================================================
    elif menu == "Jadwal & Peran Bakti":
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        col_j1, col_j2 = st.columns([1, 10])
        with col_j1:
            st.image("https://img.icons8.com/fluency/96/broom.png", width=55)
        with col_j2:
            st.subheader("Pilih Peran Gotong Royong Anda")
            st.write("Bukan pengganti tatap muka, melainkan alat agar yang tidak bisa kerja fisik tetap bisa berkontribusi.")
        
        peran = st.radio(
            f"Kontribusi untuk {user['nama']} ({user['no_rumah']}) pada Kerja Bakti Minggu ini:",
            [
                "Tenaga Fisik (Bersih-bersih saluran air & pemangkasan dahan)",
                "Konsumsi (Menyediakan air mineral, teh hangat, atau makanan ringan)",
                "Pinjamkan Alat (Cangkul, sapu lidi, gerobak dorong, tangga)",
                "Dokumentasi & Publikasi (Tim Karang Taruna)"
            ]
        )
        if st.button("Konfirmasi Peran Saya", type="primary"):
            st.success(f"Terima kasih **{user['nama']}**! Peran Anda tercatat sebagai: **{peran}**.")
        st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================================================
    # MENU 3: LAPOR LINGKUNGAN
    # ==========================================================================
    elif menu == "Lapor Lingkungan":
        col_l1, col_l2 = st.columns([1, 1])
        with col_l1:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.subheader("Buat Laporan Masalah")
            with st.form("form_lapor_glass"):
                kat = st.selectbox("Jenis Masalah", ["Lampu Jalan Mati", "Selokan Mampet", "Jalan Berlubang", "Sampah Liar"])
                lok = st.text_input("Lokasi Spesifik", placeholder="Contoh: Pertigaan Gang Melati")
                foto = st.file_uploader("Foto Kondisi Lapangan", type=["jpg", "png"])
                if st.form_submit_button("Kirim Laporan"):
                    if lok:
                        st.success("Laporan terkirim ke Pengurus RT & Karang Taruna!")
                    else:
                        st.warning("Isi lokasi terlebih dahulu.")
            st.markdown('</div>', unsafe_allow_html=True)

        with col_l2:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.subheader("Status Tindak Lanjut")
            st.success("**Lampu Jalan Blok B Mati** — *Selesai Diperbaiki* (Diganti LED baru)")
            st.warning("**Selokan Mampet Gang Mawar** — *Sedang Diproses* (Masuk jadwal kerja bakti)")
            st.error("**Tutup Gorong-gorong Retak** — *Menunggu Pengecekan Pengurus*")
            st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================================================
    # MENU 4: USULAN MUSYAWARAH
    # ==========================================================================
    elif menu == "Usulan Musyawarah":
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("Usulan Warga Sebelum Musyawarah Tatap Muka")
        
        with st.form("form_usulan_baru"):
            ide_baru = st.text_input("Tulis Usulan Baru Anda", placeholder="Contoh: Pengadaan APAR di Pos Ronda")
            if st.form_submit_button("Kirim Usulan"):
                if ide_baru:
                    st.success(f"Usulan '{ide_baru}' berhasil ditambahkan!")

        st.divider()
        if "v_glass1" not in st.session_state:
            st.session_state.v_glass1 = 24
        if "v_glass2" not in st.session_state:
            st.session_state.v_glass2 = 19

        c_u1, c_u2 = st.columns([4, 1])
        with c_u1:
            st.markdown("**1. Pemasangan Cermin Cembung di Tikungan Pos Ronda** (Oleh: Pak Adi)")
        with c_u2:
            if st.button(f"Dukung ({st.session_state.v_glass1})", key="vg1"):
                st.session_state.v_glass1 += 1
                st.rerun()

        c_u3, c_u4 = st.columns([4, 1])
        with c_u3:
            st.markdown("**2. Bank Sampah Anorganik Dikelola Karang Taruna** (Oleh: Aisyah)")
        with c_u4:
            if st.button(f"Dukung ({st.session_state.v_glass2})", key="vg2"):
                st.session_state.v_glass2 += 1
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================================================
    # MENU 5: KAS & IURAN WARGA
    # ==========================================================================
    elif menu == "Kas & Iuran Warga":
        col_k1, col_k2 = st.columns([1, 1.3])
        with col_k1:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.subheader(f"Iuran Pribadi: {user['nama']}")
            st.caption("Privasi Terjaga: Status tunggakan hanya dilihat masing-masing warga & Bendahara.")
            st.metric("Tagihan Desember 2026", "Rp 25.000", "Status: Belum Lunas")
            metode = st.selectbox("Metode Bayar", ["QRIS Kas RT 04", "Tunai ke Bendahara RT"])
            if st.button("Bayar Iuran", type="primary"):
                if "QRIS" in metode:
                    st.image("https://img.icons8.com/fluency/144/qr-code.png", width=130, caption="Scan QRIS Kas RT 04")
                else:
                    st.success("Dicatat! Silakan serahkan tunai ke Bendahara RT.")
            st.markdown('</div>', unsafe_allow_html=True)

        with col_k2:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.subheader("Laporan Kas Terbuka RT 04")
            df_kas = pd.DataFrame({
                "Tanggal": ["01 Des", "02 Des", "03 Des"],
                "Keterangan": ["Iuran Warga Minggu 1", "Beli 3 Lampu LED Jalan", "Konsumsi Rapat RT"],
                "Jenis": ["Masuk", "Keluar", "Keluar"],
                "Nominal": ["Rp 1.125.000", "Rp 330.000", "Rp 150.000"]
            })
            st.dataframe(df_kas, use_container_width=True, hide_index=True)
            st.markdown('</div>', unsafe_allow_html=True)
