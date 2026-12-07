import streamlit as st
import pandas as pd

# Pengaturan Halaman
st.set_page_config(
    page_title="WargaSigap - Glassy Dashboard V2",
    page_icon="https://img.icons8.com/fluency/48/neighborhood.png",
    layout="wide"
)

# ==============================================================================
# CSS KUSTOM: GLASSY DASHBOARD V2 (VISIONOS / WARM CHAMPAGNE & EMERALD)
# ==============================================================================
st.markdown("""
<style>
/* Latar belakang ruang hangat blur ala VisionOS */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(125deg, #d7c7b7 0%, #b89f8d 35%, #8c7362 70%, #635147 100%);
    color: #241c18;
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}

/* Sembunyikan sidebar bawaan agar fokus pada bingkai kaca utama */
[data-testid="stSidebar"] {
    display: none;
}

/* Top Pill Bar (Mirip bilah "Welcome, Code XR" di atas) */
.top-pill-bar {
    background: rgba(255, 250, 245, 0.45);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border-radius: 50px;
    border: 1px solid rgba(255, 255, 255, 0.6);
    padding: 8px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 18px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.06);
}

/* Bingkai Kaca Utama (Glass Window Container) */
.glass-window {
    background: rgba(250, 244, 238, 0.42);
    backdrop-filter: blur(22px);
    -webkit-backdrop-filter: blur(22px);
    border-radius: 28px;
    border: 1.5px solid rgba(255, 255, 255, 0.65);
    padding: 26px;
    box-shadow: 0 16px 40px rgba(35, 24, 18, 0.16);
    margin-bottom: 16px;
}

/* Sub-kartu Kaca di dalam Window */
.glass-subcard {
    background: rgba(255, 252, 249, 0.58);
    border-radius: 20px;
    border: 1px solid rgba(255, 255, 255, 0.75);
    padding: 18px;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04);
    margin-bottom: 14px;
}

/* Kartu Hijau Emerald (Seperti kartu "$821" pada Glassy V2) */
.card-emerald {
    background: linear-gradient(135deg, #2b8a6e 0%, #1d6b54 100%);
    border-radius: 18px;
    border: 1px solid rgba(255, 255, 255, 0.45);
    padding: 16px;
    color: white;
    box-shadow: 0 8px 20px rgba(29, 107, 84, 0.25);
}

/* Kartu Mini Kaca (Seperti kartu $596, $742, $502) */
.card-mini-glass {
    background: rgba(255, 255, 255, 0.65);
    border-radius: 18px;
    border: 1px solid rgba(255, 255, 255, 0.8);
    padding: 16px;
    color: #241c18;
}

/* Grafik Batang Vertikal CSS (Mirip Total Income V2) */
.bar-wrap {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    height: 115px;
    padding-top: 15px;
    gap: 8px;
}
.bar-col {
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
}
.bar-fill-green {
    width: 100%;
    max-width: 18px;
    background: #2b8a6e;
    border-radius: 6px;
}
.bar-fill-dark {
    width: 100%;
    max-width: 18px;
    background: #2c2522;
    border-radius: 6px;
}
.bar-fill-coral {
    width: 100%;
    max-width: 18px;
    background: #e05a3a;
    border-radius: 6px;
}

/* Donut Ring Progress (Mirip halaman Savings & Goals V2) */
.ring-v2 {
    width: 78px;
    height: 78px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 10px auto;
}
.ring-v2-inner {
    width: 58px;
    height: 58px;
    border-radius: 50%;
    background: #f6efe9;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 800;
    font-size: 14px;
    color: #241c18;
}

/* Tombol Kapsul Navigasi (Floating Bottom Dock Style) */
.stButton>button {
    width: 100%;
    border-radius: 50px !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    border: 1px solid rgba(255, 255, 255, 0.7) !important;
    background: rgba(255, 252, 249, 0.72) !important;
    color: #241c18 !important;
    padding: 8px 14px !important;
    transition: all 0.2s ease;
}
.stButton>button:hover {
    background: #241c18 !important;
    color: #ffffff !important;
}
.stButton>button[kind="primary"] {
    background: #241c18 !important;
    color: #ffffff !important;
    box-shadow: 0 4px 14px rgba(36, 28, 24, 0.28);
}
</style>
""", unsafe_allow_html=True)

# Inisialisasi Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_data" not in st.session_state:
    st.session_state.user_data = {}
if "active_menu" not in st.session_state:
    st.session_state.active_menu = "Overview"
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
# HALAMAN 1: GERBANG PENDAFTARAN & LOGIN (GLASS V2)
# ==============================================================================
if not st.session_state.logged_in:
    _, col_c, _ = st.columns([1, 1.8, 1])
    with col_c:
        st.markdown("""
            <div class="glass-window" style="text-align:center;">
                <img src="https://img.icons8.com/fluency/96/neighborhood.png" width="60">
                <h2 style="margin:8px 0 4px 0;">WargaSigap</h2>
                <p style="font-size:13px; opacity:0.8; margin-bottom:0;">
                    Platform Koordinasi & Gotong Royong RT 04 / RW 02
                </p>
            </div>
        """, unsafe_allow_html=True)

        tab_daftar, tab_masuk = st.tabs(["Daftar Warga Baru", "Masuk Akun Warga"])

        with tab_daftar:
            st.markdown('<div class="glass-subcard">', unsafe_allow_html=True)
            with st.form("form_reg_v2"):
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
                if st.form_submit_button("Daftar & Masuk ke Dashboard", type="primary"):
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
            st.markdown('<div class="glass-subcard">', unsafe_allow_html=True)
            with st.form("form_login_v2"):
                login_wa = st.text_input("Nomor WhatsApp", value="08123456789")
                login_pin = st.text_input("PIN (4 Angka)", type="password", value="1234")
                if st.form_submit_button("Masuk Sekarang", type="primary"):
                    users = st.session_state.registered_users
                    if login_wa in users and users[login_wa]["pin"] == login_pin:
                        st.session_state.user_data = users[login_wa]
                        st.session_state.logged_in = True
                        st.rerun()
                    else:
                        st.error("Nomor WA tidak terdaftar atau PIN salah.")
            st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# HALAMAN 2: GLASSY DASHBOARD V2 UTAMA
# ==============================================================================
else:
    user = st.session_state.user_data

    # --- TOP PILL BAR (MIRIP "Welcome, Code XR" DI GAMBAR V2) ---
    st.markdown(f"""
        <div class="top-pill-bar">
            <div style="display:flex; align-items:center; gap:10px;">
                <img src="https://img.icons8.com/fluency/48/user-male-circle.png" width="28">
                <span style="font-weight:600; font-size:13px;">Welcome, {user['nama']} ({user['no_rumah']})</span>
            </div>
            <div style="font-size:12px; opacity:0.85;">
                ● Info penting juga dicetak di Papan Pengumuman Pos Ronda
            </div>
            <div style="font-size:12px; font-weight:600; background:rgba(255,255,255,0.6); padding:4px 12px; border-radius:20px;">
                RT 04 / RW 02
            </div>
        </div>
    """, unsafe_allow_html=True)

    # --- FLOATING DOCK NAVIGATION (KAPSUL NAVIGASI V2) ---
    nav_col1, nav_col2, nav_col3, nav_col4, nav_col5, nav_col6 = st.columns([1.2, 1.3, 1.3, 1.3, 1.3, 0.9])
    menus = [
        ("Overview", nav_col1),
        ("Gotong Royong", nav_col2),
        ("Lapor Masalah", nav_col3),
        ("Usulan Warga", nav_col4),
        ("Kas & Iuran", nav_col5)
    ]
    for label, col in menus:
        with col:
            b_type = "primary" if st.session_state.active_menu == label else "secondary"
            if st.button(label, key=f"v2_nav_{label}", type=b_type):
                st.session_state.active_menu = label
                st.rerun()
    with nav_col6:
        if st.button("Keluar", key="v2_logout"):
            st.session_state.logged_in = False
            st.session_state.user_data = {}
            st.rerun()

    st.write("")
    active = st.session_state.active_menu

    # ==========================================================================
    # VIEW 1: OVERVIEW (MIRIP GAMBAR PERTAMA GLASSY V2)
    # ==========================================================================
    if active == "Overview":
        st.markdown(f"""
            <h2 style="margin:0 0 2px 0; font-weight:700;">Selamat Pagi, {user['nama']}</h2>
            <p style="font-size:13px; opacity:0.75; margin-bottom:16px;">Ringkasan kelembagaan dinamis, transparansi kas, dan gotong royong RT 04.</p>
        """, unsafe_allow_html=True)

        # BARIS ATAS: 3 KOLOM BENTO (Saldo Kas, 4 Kotak Ringkasan dengan 1 Hijau Emerald, & Grafik Batang)
        c1, c2, c3 = st.columns([1.25, 1.25, 1.1])

        # KOLOM 1: SALDO KAS RT & AKSI CEPAT (Mirip kartu "$505,233.22")
        with c1:
            st.markdown("""
                <div class="glass-subcard">
                    <div style="font-size:12px; opacity:0.7; font-weight:600;">Total Saldo Kas RT 04</div>
                    <div style="font-size:30px; font-weight:800; margin:4px 0 12px 0;">Rp 4.895.000</div>
                    <div style="display:flex; gap:10px; margin-bottom:14px;">
                        <div style="flex:1; background:#241c18; color:white; text-align:center; padding:8px; border-radius:20px; font-size:12px; font-weight:600;">
                            Bayar QRIS
                        </div>
                        <div style="flex:1; background:rgba(255,255,255,0.8); text-align:center; padding:8px; border-radius:20px; font-size:12px; font-weight:600;">
                            Privasi Terjaga
                        </div>
                    </div>
                    <div style="background:rgba(255,255,255,0.55); border-radius:14px; padding:10px; display:flex; justify-content:space-between; font-size:11px;">
                        <div><span style="opacity:0.7;">Kas Rutin</span><br><b>Rp 3.245.000</b></div>
                        <div><span style="opacity:0.7;">Dana Sosial</span><br><b>Rp 1.150.000</b></div>
                        <div><span style="opacity:0.7;">Karang Taruna</span><br><b>Rp 500.000</b></div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

        # KOLOM 2: 2x2 MINI CARDS (1 Hijau Emerald + 3 Kaca Putih)
        with c2:
            r1_a, r1_b = st.columns(2)
            with r1_a:
                st.markdown("""
                    <div class="card-emerald" style="margin-bottom:12px;">
                        <div style="font-size:11px; opacity:0.85;">Pemasukan Bulan Ini</div>
                        <div style="font-size:22px; font-weight:800; margin:6px 0;">Rp 1,12 Jt</div>
                        <div style="font-size:10px; opacity:0.9;">+12% dari bulan lalu</div>
                    </div>
                """, unsafe_allow_html=True)
            with r1_b:
                st.markdown("""
                    <div class="card-mini-glass" style="margin-bottom:12px;">
                        <div style="font-size:11px; opacity:0.7;">Pengeluaran RT</div>
                        <div style="font-size:22px; font-weight:800; margin:6px 0;">Rp 480 Rb</div>
                        <div style="font-size:10px; opacity:0.7;">Lampu jalan & rapat</div>
                    </div>
                """, unsafe_allow_html=True)

            r2_a, r2_b = st.columns(2)
            with r2_a:
                st.markdown("""
                    <div class="card-mini-glass">
                        <div style="font-size:11px; opacity:0.7;">Warga Terdaftar</div>
                        <div style="font-size:22px; font-weight:800; margin:6px 0;">64 KK</div>
                        <div style="font-size:10px; opacity:0.7;">Termasuk papan fisik</div>
                    </div>
                """, unsafe_allow_html=True)
            with r2_b:
                st.markdown("""
                    <div class="card-mini-glass">
                        <div style="font-size:11px; opacity:0.7;">Laporan Selesai</div>
                        <div style="font-size:22px; font-weight:800; margin:6px 0;">85%</div>
                        <div style="font-size:10px; opacity:0.7;">Respon pengurus cepat</div>
                    </div>
                """, unsafe_allow_html=True)

        # KOLOM 3: GRAFIK BATANG PARTISIPASI (Mirip Total Income Bar Chart V2)
        with c3:
            st.markdown("""
                <div class="glass-subcard" style="height:100%;">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-weight:700; font-size:14px;">Partisipasi Warga</span>
                        <span style="font-size:11px; opacity:0.7;">6 Bulan Terakhir</span>
                    </div>
                    <div class="bar-wrap">
                        <div class="bar-col"><div class="bar-fill-green" style="height:55px;"></div><div class="bar-fill-dark" style="height:20px;"></div><span style="font-size:10px;">Jul</span></div>
                        <div class="bar-col"><div class="bar-fill-green" style="height:75px;"></div><div class="bar-fill-dark" style="height:15px;"></div><span style="font-size:10px;">Agu</span></div>
                        <div class="bar-col"><div class="bar-fill-green" style="height:45px;"></div><div class="bar-fill-dark" style="height:25px;"></div><span style="font-size:10px;">Sep</span></div>
                        <div class="bar-col"><div class="bar-fill-green" style="height:65px;"></div><div class="bar-fill-dark" style="height:18px;"></div><span style="font-size:10px;">Okt</span></div>
                        <div class="bar-col"><div class="bar-fill-green" style="height:82px;"></div><div class="bar-fill-dark" style="height:12px;"></div><span style="font-size:10px;">Nov</span></div>
                        <div class="bar-col"><div class="bar-fill-coral" style="height:90px;"></div><div class="bar-fill-dark" style="height:10px;"></div><span style="font-size:10px;">Des</span></div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

        # BARIS BAWAH: TARGET GOTONG ROYONG & AKTIVITAS TERBARU
        b1, b2 = st.columns([1.1, 1.8])
        with b1:
            st.markdown("""
                <div class="glass-subcard">
                    <div style="font-weight:700; font-size:14px; margin-bottom:8px;">Target Kerja Bakti Minggu Ini</div>
                    <div style="display:flex; justify-content:space-between; font-size:12px; margin-bottom:6px;">
                        <span><b>18 Warga</b> terkonfirmasi</span>
                        <span style="opacity:0.7;">Target 24 Warga</span>
                    </div>
                    <div style="width:100%; height:10px; background:rgba(0,0,0,0.1); border-radius:10px; overflow:hidden;">
                        <div style="width:75%; height:100%; background:#2b8a6e; border-radius:10px;"></div>
                    </div>
                    <p style="font-size:11px; opacity:0.75; margin-top:10px; margin-bottom:0;">
                        Kontribusi terbagi: 9 Tenaga Fisik, 5 Konsumsi, 4 Pinjam Alat.
                    </p>
                </div>
            """, unsafe_allow_html=True)
            if st.button("Pilih Peran Gotong Royong Anda ➔", key="btn_go_bakti", type="primary"):
                st.session_state.active_menu = "Gotong Royong"
                st.rerun()

        with b2:
            st.markdown('<div class="glass-subcard">', unsafe_allow_html=True)
            st.markdown("**Aktivitas & Laporan Lingkungan Terbaru**")
            df_recent = pd.DataFrame({
                "Kode": ["RT-01", "RT-02", "RT-03"],
                "Kegiatan / Laporan": [
                    "Perbaikan Lampu Jalan Pertigaan Blok B",
                    "Pembersihan Selokan Gang Melati (Kerja Bakti)",
                    "Usulan Cermin Cembung Tikungan Pos Ronda"
                ],
                "Penanggung Jawab": ["Tim Teknis RT", "Warga & Karang Taruna", "Pak Adi (24 Dukungan)"],
                "Status": ["Selesai", "Terjadwal Minggu", "Agenda Rapat"]
            })
            st.dataframe(df_recent, use_container_width=True, hide_index=True)
            st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================================================
    # VIEW 2: GOTONG ROYONG & TARGET PERAN (MIRIP GAMBAR KE-2 GLASSY V2)
    # ==========================================================================
    elif active == "Gotong Royong":
        st.markdown("<h2>Gotong Royong & Peran Warga</h2>", unsafe_allow_html=True)
        st.caption("Budaya gotong royong yang adaptif: yang berhalangan kerja fisik tetap bisa berkontribusi lewat konsumsi atau alat.")

        # 5 KARTU LINGKARAN PROGRES PERAN (Mirip Savings & Goals V2)
        g1, g2, g3, g4, g5 = st.columns(5)
        goals = [
            ("Tenaga Fisik", "75%", "#e05a3a", "9 / 12 Warga", g1),
            ("Konsumsi", "84%", "#2b8a6e", "5 / 6 Warga", g2),
            ("Pinjam Alat", "80%", "#e05a3a", "4 / 5 Warga", g3),
            ("Dokumentasi", "100%", "#2b8a6e", "Karang Taruna", g4),
            ("Dana Kas", "92%", "#e05a3a", "45 / 49 KK", g5),
        ]
        for title, pct, color, sub, col in goals:
            with col:
                st.markdown(f"""
                    <div class="glass-subcard" style="text-align:center; padding:14px;">
                        <div style="font-size:12px; font-weight:700;">{title}</div>
                        <div class="ring-v2" style="background: conic-gradient({color} 0% {pct}, rgba(0,0,0,0.08) {pct} 100%);">
                            <div class="ring-v2-inner">{pct}</div>
                        </div>
                        <div style="font-size:11px; opacity:0.75;">{sub}</div>
                    </div>
                """, unsafe_allow_html=True)

        st.markdown('<div class="glass-subcard">', unsafe_allow_html=True)
        st.subheader(f"Konfirmasi Peran untuk {user['nama']} ({user['no_rumah']})")
        peran = st.radio(
            "Pilih peran kontribusi pada Kerja Bakti Minggu, 13 Desember 2026 (07.00 WIB):",
            [
                "Tenaga Fisik (Bersih-bersih saluran air & pemangkasan pohon)",
                "Konsumsi (Menyediakan air minum, gorengan, atau teh hangat)",
                "Pinjamkan Alat (Cangkul, sapu lidi, gerobak dorong, tangga)",
                "Dokumentasi & Papan Pengumuman (Karang Taruna)"
            ]
        )
        if st.button("Simpan & Konfirmasi Peran Saya", type="primary"):
            st.success(f"Terima kasih **{user['nama']}**! Peran Anda tercatat sebagai: **{peran}**.")
        st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================================================
    # VIEW 3: LAPOR MASALAH LINGKUNGAN
    # ==========================================================================
    elif active == "Lapor Masalah":
        st.markdown("<h2>Lapor & Pantau Masalah Lingkungan</h2>", unsafe_allow_html=True)
        col_l1, col_l2 = st.columns([1, 1.2])
        with col_l1:
            st.markdown('<div class="glass-subcard">', unsafe_allow_html=True)
            st.subheader("Buat Laporan Baru")
            with st.form("form_lapor_v2"):
                kat = st.selectbox("Kategori", ["Lampu Jalan Mati", "Selokan Mampet", "Jalan Rusak", "Sampah Liar"])
                lok = st.text_input("Lokasi Spesifik", placeholder="Contoh: Depan Rumah No. 18")
                foto = st.file_uploader("Unggah Foto Bukti", type=["jpg", "png"])
                if st.form_submit_button("Kirim Laporan", type="primary"):
                    if lok:
                        st.success("Laporan diterbitkan! Pengurus RT akan segera menindaklanjuti.")
                    else:
                        st.warning("Isi lokasi terlebih dahulu.")
            st.markdown('</div>', unsafe_allow_html=True)

        with col_l2:
            st.markdown('<div class="glass-subcard">', unsafe_allow_html=True)
            st.subheader("Progres Tindak Lanjut Pengurus")
            st.success("**Lampu Jalan Pertigaan Blok B** — *Selesai Diperbaiki* (Sudah diganti LED baru)")
            st.warning("**Selokan Mampet Gang Melati** — *Sedang Diproses* (Dijadwalkan pada Kerja Bakti Minggu)")
            st.error("**Tutup Gorong-gorong Besi Retak** — *Menunggu Pengecekan Pengurus*")
            st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================================================
    # VIEW 4: USULAN WARGA (PRA-MUSYAWARAH)
    # ==========================================================================
    elif active == "Usulan Warga":
        st.markdown("<h2>Kotak Usulan Pra-Musyawarah</h2>", unsafe_allow_html=True)
        st.markdown('<div class="glass-subcard">', unsafe_allow_html=True)
        with st.form("form_usul_v2"):
            usul = st.text_input("Sampaikan Ide / Usulan Anda untuk Rapat RT:", placeholder="Contoh: Pemasangan Portal Otomatis Gang Mawar")
            if st.form_submit_button("Kirim Usulan", type="primary"):
                if usul:
                    st.success(f"Usulan '{usul}' berhasil masuk ke daftar diskusi warga!")

        st.divider()
        if "v2_vote1" not in st.session_state:
            st.session_state.v2_vote1 = 24
        if "v2_vote2" not in st.session_state:
            st.session_state.v2_vote2 = 19

        u1, u2 = st.columns([4, 1])
        with u1:
            st.markdown("**1. Pemasangan Cermin Cembung di Tikungan Pos Ronda** (Pengusul: Pak Adi)")
        with u2:
            if st.button(f"Dukung ({st.session_state.v2_vote1})", key="btn_v2_1"):
                st.session_state.v2_vote1 += 1
                st.rerun()

        u3, u4 = st.columns([4, 1])
        with u3:
            st.markdown("**2. Bank Sampah Anorganik Dikelola Karang Taruna** (Pengusul: Aisyah)")
        with u4:
            if st.button(f"Dukung ({st.session_state.v2_vote2})", key="btn_v2_2"):
                st.session_state.v2_vote2 += 1
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    # ==========================================================================
    # VIEW 5: KAS & IURAN WARGA (MIRIP GAMBAR KE-3 REPORTS V2)
    # ==========================================================================
    elif active == "Kas & Iuran":
        st.markdown("<h2>Transparansi Kas & Iuran Warga</h2>", unsafe_allow_html=True)
        
        k1, k2, k3, k4 = st.columns(4)
        k1.markdown('<div class="card-mini-glass"><div style="font-size:11px;">Saldo Kas RT</div><div style="font-size:22px; font-weight:800;">Rp 4.895.000</div></div>', unsafe_allow_html=True)
        k2.markdown('<div class="card-mini-glass"><div style="font-size:11px;">Pemasukan Des</div><div style="font-size:22px; font-weight:800;">Rp 1.125.000</div></div>', unsafe_allow_html=True)
        k3.markdown('<div class="card-mini-glass"><div style="font-size:11px;">Pengeluaran Des</div><div style="font-size:22px; font-weight:800;">Rp 480.000</div></div>', unsafe_allow_html=True)
        k4.markdown('<div class="card-emerald"><div style="font-size:11px;">Tingkat Kepatuhan</div><div style="font-size:22px; font-weight:800;">91.8%</div></div>', unsafe_allow_html=True)

        st.write("")
        col_iuran, col_tabel = st.columns([1, 1.4])
        with col_iuran:
            st.markdown('<div class="glass-subcard">', unsafe_allow_html=True)
            st.subheader(f"Tagihan Pribadi: {user['nama']}")
            st.caption("Privasi Terjaga: Data warga yang menunggak tidak ditampilkan ke publik.")
            st.metric("Iuran Kebersihan & Keamanan", "Rp 25.000", "Status: Belum Lunas")
            metode = st.selectbox("Metode Pembayaran", ["QRIS Kas RT 04", "Tunai ke Bendahara RT"])
            if st.button("Bayar Sekarang", type="primary"):
                if "QRIS" in metode:
                    st.image("https://img.icons8.com/fluency/144/qr-code.png", width=130, caption="Scan QRIS Kas RT 04")
                else:
                    st.success("Konfirmasi bayar tunai dicatat. Silakan serahkan ke Bendahara RT.")
            st.markdown('</div>', unsafe_allow_html=True)

        with col_tabel:
            st.markdown('<div class="glass-subcard">', unsafe_allow_html=True)
            st.subheader("Buku Kas Terbuka (Semua Warga)")
            df_kas = pd.DataFrame({
                "Tanggal": ["01 Des 2026", "02 Des 2026", "04 Des 2026", "06 Des 2026"],
                "Keterangan Transaksi": [
                    "Akumulasi Iuran Warga Minggu ke-1",
                    "Pembelian 3 Lampu LED Jalan & Kabel",
                    "Konsumsi Rapat Pengurus & Karang Taruna",
                    "Iuran Kas Sosial Warga"
                ],
                "Jenis": ["Pemasukan", "Pengeluaran", "Pengeluaran", "Pemasukan"],
                "Nominal": ["Rp 1.125.000", "Rp 330.000", "Rp 150.000", "Rp 450.000"]
            })
            st.dataframe(df_kas, use_container_width=True, hide_index=True)
            st.markdown('</div>', unsafe_allow_html=True)
