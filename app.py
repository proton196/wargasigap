import streamlit as st
import pandas as pd

# Pengaturan Halaman
st.set_page_config(
    page_title="WargaSigap - Portal RT 04 / RW 02",
    page_icon="https://img.icons8.com/fluency/48/neighborhood.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================================================================
# CSS KUSTOM: RESPONSIF DESKTOP & HP (MOBILE-FRIENDLY + ANTI-POTONG)
# ==============================================================================
st.markdown("""
<style>
/* 1. ANIMASI SMOOTH TRANSITION */
@keyframes pageContentEnter {
    0% { opacity: 0; transform: translateY(10px); }
    100% { opacity: 1; transform: translateY(0); }
}
@keyframes drawStroke {
    0% { stroke-dashoffset: 600; }
    100% { stroke-dashoffset: 0; }
}
@keyframes barRise {
    0% { transform: scaleY(0); transform-origin: bottom; }
    100% { transform: scaleY(1); transform-origin: bottom; }
}

/* 2. SHELL LUAR HIJAU TUA HUTAN */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(160deg, #194839 0%, #113227 100%) !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent !important;
}

/* KANVAS PUTIH UTAMA (DESKTOP) */
[data-testid="stMain"] {
    background-color: #f7faf9 !important;
    border-top-left-radius: 28px !important;
    border-bottom-left-radius: 28px !important;
    margin-top: 10px !important;
    margin-bottom: 10px !important;
    margin-right: 10px !important;
    box-shadow: -8px 0 32px rgba(8, 26, 20, 0.22) !important;
}

[data-testid="stMainBlockContainer"] {
    background-color: transparent !important;
    padding: 24px 32px 60px 32px !important;
    max-width: 100% !important;
    animation: pageContentEnter 0.42s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}

/* Pastikan seluruh teks & widget di area utama berwarna gelap & kontras */
[data-testid="stMain"] p,
[data-testid="stMain"] label,
[data-testid="stMain"] span,
[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4 {
    color: #1a2421;
}

/* Styling Container Bawaan Streamlit (border=True) */
[data-testid="stMain"] [data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #ffffff !important;
    border-radius: 16px !important;
    border: 1px solid #e3ebe7 !important;
    padding: 18px 20px !important;
    box-shadow: 0 3px 12px rgba(18, 53, 42, 0.035) !important;
    margin-bottom: 14px !important;
}

/* 3. STYLING SIDEBAR HIJAU TUA HUTAN */
[data-testid="stSidebar"] {
    background: #143a2e !important;
    border-right: none !important;
}
[data-testid="stSidebar"] > div:first-child {
    background: transparent !important;
    padding-top: 18px !important;
}

[data-testid="stSidebar"] button[kind="secondary"] {
    width: 100% !important;
    background: rgba(255, 255, 255, 0.08) !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    border-radius: 14px !important;
    padding: 10px 14px !important;
    text-align: left !important;
    justify-content: flex-start !important;
    transition: all 0.25s ease !important;
}
[data-testid="stSidebar"] button[kind="secondary"] p,
[data-testid="stSidebar"] button[kind="secondary"] span {
    color: #ffffff !important;
    font-weight: 600 !important;
    font-size: 13.5px !important;
}
[data-testid="stSidebar"] button[kind="secondary"]:hover {
    background: rgba(255, 255, 255, 0.18) !important;
}

[data-testid="stSidebar"] button[kind="primary"] {
    width: 100% !important;
    background: #ffffff !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 10px 14px !important;
    text-align: left !important;
    justify-content: flex-start !important;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.22) !important;
}
[data-testid="stSidebar"] button[kind="primary"] p,
[data-testid="stSidebar"] button[kind="primary"] span {
    color: #143d30 !important;
    font-weight: 800 !important;
    font-size: 13.5px !important;
}

[data-testid="stSidebarCollapsedControl"] {
    background-color: #1b4d3e !important;
    color: #ffffff !important;
    border-radius: 50% !important;
    margin-top: 10px !important;
    margin-left: 10px !important;
    box-shadow: 0 4px 12px rgba(0,0,0,0.25) !important;
}
[data-testid="stSidebarCollapsedControl"] svg {
    fill: #ffffff !important;
}

/* 4. KARTU-KARTU HTML KUSTOM */
.v10-topbar {
    background: #ffffff;
    border-radius: 14px;
    border: 1px solid #e3ebe7;
    padding: 12px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 18px;
    box-shadow: 0 2px 8px rgba(18, 53, 42, 0.03);
}

.v10-card {
    background: #ffffff;
    border-radius: 16px;
    border: 1px solid #e3ebe7;
    padding: 18px 20px;
    box-shadow: 0 3px 12px rgba(18, 53, 42, 0.035);
    margin-bottom: 14px;
    transition: transform 0.28s ease, box-shadow 0.28s ease;
}

.v10-green-card {
    background: linear-gradient(135deg, #1b4d3e 0%, #113227 100%);
    border-radius: 16px;
    padding: 20px;
    color: #ffffff !important;
    box-shadow: 0 8px 22px rgba(18, 53, 42, 0.2);
    margin-bottom: 14px;
}
.v10-green-card h2, .v10-green-card h4, .v10-green-card p, .v10-green-card span {
    color: #ffffff !important;
}

.spark-anim {
    stroke-dasharray: 600;
    stroke-dashoffset: 0;
    animation: drawStroke 1.15s ease forwards;
}
.bar-anim {
    animation: barRise 0.65s ease forwards;
}

.badge-up {
    background: #e6f4ea;
    color: #137333 !important;
    padding: 3px 9px;
    border-radius: 12px;
    font-size: 11px;
    font-weight: 700;
    white-space: nowrap;
}
.badge-warn {
    background: #fef7e0;
    color: #b06000 !important;
    padding: 3px 9px;
    border-radius: 12px;
    font-size: 11px;
    font-weight: 700;
    white-space: nowrap;
}
.badge-high {
    background: #fce8e6;
    color: #c5221f !important;
    padding: 3px 10px;
    border-radius: 12px;
    font-size: 11px;
    font-weight: 700;
    white-space: nowrap;
}

.semi-gauge-wrap {
    width: 180px;
    height: 90px;
    position: relative;
    overflow: hidden;
    margin: 10px auto 6px auto;
}
.semi-gauge-bg {
    width: 180px;
    height: 180px;
    border-radius: 50%;
    background: conic-gradient(from 270deg, #1b4d3e 0deg 136deg, #e6ece9 136deg 180deg, transparent 180deg);
    display: flex;
    align-items: center;
    justify-content: center;
}
.semi-gauge-inner {
    width: 136px;
    height: 136px;
    border-radius: 50%;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    padding-top: 24px;
}

.donut-v10 {
    width: 120px;
    height: 120px;
    min-width: 120px;
    border-radius: 50%;
    background: conic-gradient(#1b4d3e 0% 42%, #4caf50 42% 68%, #f4b400 68% 85%, #e06040 85% 100%);
    display: flex;
    align-items: center;
    justify-content: center;
}
.donut-v10-inner {
    width: 76px;
    height: 76px;
    border-radius: 50%;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
}

.legend-dot {
    display: inline-block;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    margin-right: 6px;
}

/* TOMBOL DI AREA UTAMA (HIJAU HUTAN) */
[data-testid="stMain"] button[kind="primary"],
[data-testid="stMain"] [data-testid="stFormSubmitButton"] button {
    background-color: #1b4d3e !important;
    color: #ffffff !important;
    border-radius: 10px !important;
    border: none !important;
    font-weight: 600 !important;
    width: 100% !important;
}
[data-testid="stMain"] button[kind="primary"] p,
[data-testid="stMain"] [data-testid="stFormSubmitButton"] button p {
    color: #ffffff !important;
}

[data-testid="stMain"] button[kind="secondary"] {
    background-color: #ffffff !important;
    color: #143d30 !important;
    border: 1px solid #d5e0dc !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    width: 100% !important;
}

/* ============================================================================
   5. ATURAN KHUSUS LAYAR HP / MOBILE (LEBAR <= 768px)
   ============================================================================ */
@media (max-width: 768px) {
    /* Hilangkan margin & lengkungan samping agar layar HP full 100% */
    [data-testid="stMain"] {
        border-radius: 0px !important;
        margin: 0px !important;
        box-shadow: none !important;
    }

    /* Padding lebih ramping & beri ruang di atas untuk tombol hamburger Streamlit */
    [data-testid="stMainBlockContainer"] {
        padding: 48px 14px 48px 14px !important;
    }

    /* Topbar menyesuaikan layar HP secara vertikal */
    .v10-topbar {
        padding: 10px 14px !important;
        flex-direction: column !important;
        align-items: flex-start !important;
        font-size: 12px !important;
    }

    /* Kartu lebih rapat agar nyaman di-scroll di HP */
    .v10-card {
        padding: 14px 16px !important;
        border-radius: 14px !important;
    }

    [data-testid="stMain"] [data-testid="stVerticalBlockBorderWrapper"] {
        padding: 14px 14px !important;
    }

    /* Ukuran judul menyesuaikan layar HP */
    [data-testid="stMain"] h2 {
        font-size: 20px !important;
        line-height: 1.25 !important;
    }
    [data-testid="stMain"] h3 {
        font-size: 17px !important;
    }

    /* Perkecil sedikit tombol navigasi mobile agar muat rapi */
    [data-testid="stMain"] button {
        padding: 8px 10px !important;
        font-size: 13px !important;
    }
}
</style>
""", unsafe_allow_html=True)

# Inisialisasi Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_data" not in st.session_state:
    st.session_state.user_data = {}
if "active_menu" not in st.session_state:
    st.session_state.active_menu = "Dashboard"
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
    _, col_c, _ = st.columns([1, 1.5, 1])
    with col_c:
        st.markdown("""
            <div class="v10-green-card" style="text-align:center;">
                <img src="https://img.icons8.com/fluency/96/neighborhood.png" width="54">
                <h2 style="margin:8px 0 2px 0; color:white;">WargaSigap</h2>
                <p style="margin:0; font-size:13px; color:#cde0da;">Sistem Koordinasi & Gotong Royong RT 04 / RW 02</p>
            </div>
        """, unsafe_allow_html=True)

        tab_daftar, tab_masuk = st.tabs(["Daftar Warga Baru", "Masuk Akun Warga"])

        with tab_daftar:
            with st.container(border=True):
                with st.form("form_reg_v10", border=False):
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

        with tab_masuk:
            with st.container(border=True):
                with st.form("form_login_v10", border=False):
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

# ==============================================================================
# HALAMAN 2: WORKSPACE UTAMA (DESKTOP & MOBILE READY)
# ==============================================================================
else:
    user = st.session_state.user_data
    active = st.session_state.active_menu

    nav_options = [
        ("Dashboard", "Dashboard", "https://img.icons8.com/fluency/48/combo-chart.png"),
        ("Gotong Royong", "Jadwal & Peran", "https://img.icons8.com/fluency/48/handshake.png"),
        ("Lapor Masalah", "Lapor Lingkungan", "https://img.icons8.com/fluency/48/siren.png"),
        ("Usulan Warga", "Usulan Musyawarah", "https://img.icons8.com/fluency/48/idea.png"),
        ("Kas & Iuran", "Kas & Iuran Warga", "https://img.icons8.com/fluency/48/money-bag.png")
    ]

    # --- SIDEBAR HIJAU TUA HUTAN (UNTUK DESKTOP & DRAWER HP) ---
    with st.sidebar:
        st.markdown("""
            <div style="display:flex; align-items:center; gap:10px; padding:4px 4px 18px 4px;">
                <img src="https://img.icons8.com/fluency/96/neighborhood.png" width="38">
                <div>
                    <div style="font-weight:800; font-size:17px; color:#ffffff;">WargaSigap</div>
                    <div style="font-size:11px; color:#a8cabf;">Portal RT 04 / RW 02</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        for key_name, label_text, icon_url in nav_options:
            c_ico, c_btn = st.columns([0.2, 0.8])
            with c_ico:
                st.markdown(f"<div style='padding-top:8px; text-align:center;'><img src='{icon_url}' width='22'></div>", unsafe_allow_html=True)
            with c_btn:
                b_type = "primary" if active == key_name else "secondary"
                if st.button(label_text, key=f"side_{key_name}", type=b_type):
                    st.session_state.active_menu = key_name
                    st.rerun()

        st.markdown("<div style='height:24px;'></div>", unsafe_allow_html=True)

        st.markdown("""
            <div style="background:rgba(255,255,255,0.1); border-radius:14px; padding:12px; margin-bottom:14px;">
                <div style="display:flex; justify-content:space-between; font-size:11px; color:#ffffff; margin-bottom:6px;">
                    <span>Target Gotong Royong</span>
                    <b>76%</b>
                </div>
                <div style="width:100%; height:6px; background:rgba(255,255,255,0.2); border-radius:6px;">
                    <div style="width:76%; height:100%; background:#4ade80; border-radius:6px;"></div>
                </div>
                <div style="font-size:10px; color:#b8d6cc; margin-top:6px;">18 dari 24 KK terkonfirmasi</div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
            <div style="display:flex; align-items:center; gap:10px; padding:8px 4px; border-top:1px solid rgba(255,255,255,0.15); margin-bottom:8px;">
                <img src="https://img.icons8.com/fluency/48/user-male-circle.png" width="34">
                <div>
                    <div style="font-size:13px; font-weight:700; color:#ffffff;">{user['nama']}</div>
                    <div style="font-size:11px; color:#a8cabf;">{user['no_rumah']}</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        c_out_ico, c_out_btn = st.columns([0.2, 0.8])
        with c_out_ico:
            st.markdown("<div style='padding-top:8px; text-align:center;'><img src='https://img.icons8.com/fluency/48/exit.png' width='20'></div>", unsafe_allow_html=True)
        with c_out_btn:
            if st.button("Keluar Akun", key="v10_logout", type="secondary"):
                st.session_state.logged_in = False
                st.session_state.user_data = {}
                st.rerun()

    # --- NAVIGASI CEPAT DI ATAS (MEMUDAHKAN PENGGUNA HP TANPA BUKA SIDEBAR) ---
    nav_cols = st.columns(5)
    short_labels = ["Dashboard", "Jadwal", "Lapor", "Usulan", "Kas & Iuran"]
    for idx, (key_name, _, _) in enumerate(nav_options):
        with nav_cols[idx]:
            btn_style = "primary" if active == key_name else "secondary"
            if st.button(short_labels[idx], key=f"top_nav_{key_name}", type=btn_style):
                st.session_state.active_menu = key_name
                st.rerun()

    # --- TOP BAR PUTIH BERSIH ---
    st.markdown(f"""
        <div class="v10-topbar">
            <div style="display:flex; align-items:center; gap:8px; font-size:13px; font-weight:600; color:#2b3d37;">
                <img src="https://img.icons8.com/fluency/48/calendar--v1.png" width="20">
                <span>Selasa, 8 Des 2026 • <span style="color:#1b4d3e;">Papan Pos Ronda: Sinkron</span></span>
            </div>
            <div style="display:flex; align-items:center; gap:6px; font-size:12px; color:#4c615a;">
                <img src="https://img.icons8.com/fluency/48/verified-badge.png" width="18">
                <span>Warga: <b>{user['nama']} ({user['no_rumah']})</b></span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # ==========================================================================
    # HALAMAN 1: DASHBOARD OVERVIEW
    # ==========================================================================
    if active == "Dashboard":
        col_h1, col_h2 = st.columns([3, 1])
        with col_h1:
            st.markdown(f"""
                <div style="font-size:11px; font-weight:700; color:#1b4d3e; letter-spacing:0.8px;">RINGKASAN LINGKUNGAN RT 04</div>
                <h2 style="margin:2px 0 4px 0; font-weight:800; color:#122620;">Selamat Pagi, {user['nama']}</h2>
                <p style="font-size:13px; color:#5c6f68; margin-bottom:10px;">
                    Ada 2 jadwal gotong royong minggu ini dan 1 laporan lingkungan menunggu tindak lanjut.
                </p>
            """, unsafe_allow_html=True)
        with col_h2:
            if st.button("+ Buat Laporan / Usulan", type="primary", key="top_cta"):
                st.session_state.active_menu = "Lapor Masalah"
                st.rerun()

        # BARIS 1: 4 KARTU METRIK
        k1, k2, k3, k4 = st.columns(4)
        with k1:
            st.markdown("""
                <div class="v10-card">
                    <div style="display:flex; align-items:center; gap:8px; font-size:12px; color:#5c6f68; font-weight:600;">
                        <img src="https://img.icons8.com/fluency/48/money-bag.png" width="20"> Saldo Kas RT 04
                    </div>
                    <div style="display:flex; justify-content:space-between; align-items:flex-end; margin:6px 0;">
                        <span style="font-size:22px; font-weight:800; color:#122620;">Rp 4,89 Jt</span>
                        <svg width="65" height="26"><path class="spark-anim" d="M2 24 Q 18 20, 35 12 T 63 4" fill="none" stroke="#1b4d3e" stroke-width="2.5"/></svg>
                    </div>
                    <span class="badge-up">+12.4%</span> <span style="font-size:11px; color:#7a8c86;">dari bulan lalu</span>
                </div>
            """, unsafe_allow_html=True)

        with k2:
            st.markdown("""
                <div class="v10-card">
                    <div style="display:flex; align-items:center; gap:8px; font-size:12px; color:#5c6f68; font-weight:600;">
                        <img src="https://img.icons8.com/fluency/48/handshake.png" width="20"> Partisipasi Bakti
                    </div>
                    <div style="display:flex; justify-content:space-between; align-items:flex-end; margin:6px 0;">
                        <span style="font-size:22px; font-weight:800; color:#122620;">76%</span>
                        <svg width="65" height="26"><path class="spark-anim" d="M2 22 Q 22 14, 38 16 T 63 5" fill="none" stroke="#1b4d3e" stroke-width="2.5"/></svg>
                    </div>
                    <span class="badge-up">+8.2%</span> <span style="font-size:11px; color:#7a8c86;">tenaga, konsumsi & alat</span>
                </div>
            """, unsafe_allow_html=True)

        with k3:
            st.markdown("""
                <div class="v10-card">
                    <div style="display:flex; align-items:center; gap:8px; font-size:12px; color:#5c6f68; font-weight:600;">
                        <img src="https://img.icons8.com/fluency/48/ok.png" width="20"> Laporan Selesai
                    </div>
                    <div style="display:flex; justify-content:space-between; align-items:flex-end; margin:6px 0;">
                        <span style="font-size:22px; font-weight:800; color:#122620;">85.0%</span>
                        <svg width="65" height="26"><path class="spark-anim" d="M2 20 Q 20 25, 40 12 T 63 6" fill="none" stroke="#1b4d3e" stroke-width="2.5"/></svg>
                    </div>
                    <span class="badge-up">+3.1 pts</span> <span style="font-size:11px; color:#7a8c86;">respon cepat pengurus</span>
                </div>
            """, unsafe_allow_html=True)

        with k4:
            st.markdown("""
                <div class="v10-card">
                    <div style="display:flex; align-items:center; gap:8px; font-size:12px; color:#5c6f68; font-weight:600;">
                        <img src="https://img.icons8.com/fluency/48/conference-call.png" width="20"> Warga Terdaftar
                    </div>
                    <div style="display:flex; justify-content:space-between; align-items:flex-end; margin:6px 0;">
                        <span style="font-size:22px; font-weight:800; color:#122620;">64 KK</span>
                        <svg width="65" height="26"><path class="spark-anim" d="M2 25 Q 25 18, 45 10 T 63 4" fill="none" stroke="#1b4d3e" stroke-width="2.5"/></svg>
                    </div>
                    <span class="badge-up">+4 KK</span> <span style="font-size:11px; color:#7a8c86;">termasuk data papan fisik</span>
                </div>
            """, unsafe_allow_html=True)

        # BARIS 2: STRIP AKSI CEPAT
        a1, a2, a3, a4 = st.columns(4)
        with a1:
            st.markdown("""
                <div class="v10-card" style="padding:14px;">
                    <div style="display:flex; align-items:center; gap:8px; font-size:13px; font-weight:700; color:#122620;">
                        <img src="https://img.icons8.com/fluency/48/broom.png" width="22"> Kerja Bakti Minggu
                    </div>
                    <div style="font-size:12px; color:#5c6f68; margin-top:4px;">18 warga siap • Pilih peran Anda</div>
                </div>
            """, unsafe_allow_html=True)
            if st.button("Pilih Peran Bakti", key="act_1"):
                st.session_state.active_menu = "Gotong Royong"
                st.rerun()

        with a2:
            st.markdown("""
                <div class="v10-card" style="padding:14px;">
                    <div style="display:flex; align-items:center; gap:8px; font-size:13px; font-weight:700; color:#122620;">
                        <img src="https://img.icons8.com/fluency/48/idea.png" width="22"> 2 Usulan Musyawarah
                    </div>
                    <div style="font-size:12px; color:#5c6f68; margin-top:4px;">43 total dukungan warga</div>
                </div>
            """, unsafe_allow_html=True)
            if st.button("Dukung Usulan", key="act_2"):
                st.session_state.active_menu = "Usulan Warga"
                st.rerun()

        with a3:
            st.markdown("""
                <div class="v10-card" style="padding:14px;">
                    <div style="display:flex; align-items:center; gap:8px; font-size:13px; font-weight:700; color:#122620;">
                        <img src="https://img.icons8.com/fluency/48/siren.png" width="22"> 1 Laporan Menunggu
                    </div>
                    <div style="font-size:12px; color:#5c6f68; margin-top:4px;">Tutup gorong-gorong retak</div>
                </div>
            """, unsafe_allow_html=True)
            if st.button("Pantau Laporan", key="act_3"):
                st.session_state.active_menu = "Lapor Masalah"
                st.rerun()

        with a4:
            st.markdown("""
                <div class="v10-card" style="padding:14px;">
                    <div style="display:flex; align-items:center; gap:8px; font-size:13px; font-weight:700; color:#b06000;">
                        <img src="https://img.icons8.com/fluency/48/qr-code.png" width="22"> Iuran Des: Belum Lunas
                    </div>
                    <div style="font-size:12px; color:#5c6f68; margin-top:4px;">Privasi tunggakan terjaga</div>
                </div>
            """, unsafe_allow_html=True)
            if st.button("Bayar via QRIS", key="act_4", type="primary"):
                st.session_state.active_menu = "Kas & Iuran"
                st.rerun()

        # BARIS 3: GRAFIK AREA HIJAU & SEMI-CIRCLE GAUGE
        g_left, g_right = st.columns([1.85, 1])
        with g_left:
            st.markdown("""
                <div class="v10-card">
                    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px; margin-bottom:10px;">
                        <div>
                            <div style="font-weight:700; font-size:15px; color:#122620;">Kas Masuk vs Target Iuran Bulanan</div>
                            <div style="font-size:12px; color:#5c6f68;">Transparansi pemasukan kas RT 04 semester berjalan</div>
                        </div>
                        <span class="badge-up">Terbuka untuk Warga</span>
                    </div>
                    <svg viewBox="0 0 500 130" width="100%" preserveAspectRatio="xMidYMid meet">
                        <defs>
                            <linearGradient id="gradGreen" x1="0" y1="0" x2="0" y2="1">
                                <stop offset="0%" stop-color="#1b4d3e" stop-opacity="0.35"/>
                                <stop offset="100%" stop-color="#1b4d3e" stop-opacity="0.02"/>
                            </linearGradient>
                        </defs>
                        <line x1="0" y1="30" x2="500" y2="30" stroke="#edf2f0" stroke-width="1"/>
                        <line x1="0" y1="65" x2="500" y2="65" stroke="#edf2f0" stroke-width="1"/>
                        <line x1="0" y1="100" x2="500" y2="100" stroke="#edf2f0" stroke-width="1"/>
                        <path d="M 10 105 C 90 95, 160 85, 240 60 C 320 35, 400 28, 490 15 L 490 115 L 10 115 Z" fill="url(#gradGreen)"/>
                        <path class="spark-anim" d="M 10 105 C 90 95, 160 85, 240 60 C 320 35, 400 28, 490 15" fill="none" stroke="#1b4d3e" stroke-width="3"/>
                        <path d="M 10 95 L 490 35" fill="none" stroke="#9eb3ac" stroke-width="1.5" stroke-dasharray="5,5"/>
                        <text x="10" y="128" font-size="11" fill="#7a8c86">Jul</text>
                        <text x="105" y="128" font-size="11" fill="#7a8c86">Agu</text>
                        <text x="200" y="128" font-size="11" fill="#7a8c86">Sep</text>
                        <text x="295" y="128" font-size="11" fill="#7a8c86">Okt</text>
                        <text x="390" y="128" font-size="11" fill="#7a8c86">Nov</text>
                        <text x="470" y="128" font-size="11" fill="#1b4d3e" font-weight="bold">Des</text>
                    </svg>
                </div>
            """, unsafe_allow_html=True)

        with g_right:
            st.markdown("""
                <div class="v10-card">
                    <div style="font-weight:700; font-size:15px; color:#122620;">Target Gotong Royong</div>
                    <div style="font-size:12px; color:#5c6f68;">Target partisipasi 24 KK bulan ini</div>
                    <div class="semi-gauge-wrap">
                        <div class="semi-gauge-bg">
                            <div class="semi-gauge-inner">
                                <span style="font-size:24px; font-weight:800; color:#122620;">76%</span>
                                <span style="font-size:10px; color:#5c6f68;">Tercapai</span>
                            </div>
                        </div>
                    </div>
                    <div style="font-size:12px; margin-top:8px;">
                        <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                            <span><span class="legend-dot" style="background:#1b4d3e;"></span>Tenaga Fisik</span><b>9 Warga</b>
                        </div>
                        <div style="display:flex; justify-content:space-between; margin-bottom:4px;">
                            <span><span class="legend-dot" style="background:#4caf50;"></span>Konsumsi</span><b>5 Warga</b>
                        </div>
                        <div style="display:flex; justify-content:space-between;">
                            <span><span class="legend-dot" style="background:#f4b400;"></span>Pinjam Alat</span><b>4 Warga</b>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

    # ==========================================================================
    # HALAMAN 2: JADWAL & PERAN GOTONG ROYONG
    # ==========================================================================
    elif active == "Gotong Royong":
        st.markdown("""
            <div style="font-size:11px; font-weight:700; color:#1b4d3e;">BUDAYA ADAPTIF & GOTONG ROYONG</div>
            <h2 style="margin:2px 0 4px 0; font-weight:800; color:#122620;">Jadwal Kegiatan & Pemilihan Peran</h2>
            <p style="font-size:13px; color:#5c6f68; margin-bottom:14px;">
                Pembagian peran agar warga yang berhalangan kerja fisik tetap dapat berkontribusi.
            </p>
        """, unsafe_allow_html=True)

        col_list, col_side = st.columns([2, 1])

        with col_list:
            with st.container(border=True):
                st.markdown("#### Daftar Agenda & Kebutuhan Peran")
                
                agenda_items = [
                    ("Kerja Bakti Saluran Air Gang Melati", "Minggu, 13 Des • 07.00 WIB • Butuh Tenaga, Konsumsi & Alat", "Prioritas", "badge-high", "https://img.icons8.com/fluency/48/broom.png"),
                    ("Rapat Musyawarah Warga & Karang Taruna", "Sabtu, 19 Des • 19.30 WIB • Rumah Ketua RT (No. 01)", "Terjadwal", "badge-warn", "https://img.icons8.com/fluency/48/meeting.png"),
                    ("Pembaruan Papan Pengumuman Pos Ronda", "Setiap Senin • Dikelola Admin Karang Taruna", "Rutin", "badge-up", "https://img.icons8.com/fluency/48/noticeboard.png")
                ]
                for judul, sub, tag, badge_cls, ico in agenda_items:
                    st.markdown(f"""
                        <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px; padding:12px 0; border-bottom:1px solid #edf2f0;">
                            <div style="display:flex; align-items:flex-start; gap:10px;">
                                <img src="{ico}" width="28" style="margin-top:2px;">
                                <div>
                                    <div style="font-weight:700; font-size:13.5px; color:#122620;">{judul}</div>
                                    <div style="font-size:12px; color:#5c6f68;">{sub}</div>
                                </div>
                            </div>
                            <span class="{badge_cls}">{tag}</span>
                        </div>
                    """, unsafe_allow_html=True)

                st.write("")
                st.markdown(f"**Konfirmasi Peran untuk {user['nama']} ({user['no_rumah']}):**")
                peran = st.radio(
                    "Pilih bentuk kontribusi Anda pada Kerja Bakti Minggu ini:",
                    [
                        "Tenaga Fisik (Bersih-bersih saluran air & pangkas pohon)",
                        "Konsumsi (Sediakan air mineral, gorengan, atau teh hangat)",
                        "Pinjamkan Alat (Cangkul, sapu lidi, gerobak dorong, tangga)",
                        "Dokumentasi & Papan Fisik (Karang Taruna)"
                    ]
                )
                if st.button("Konfirmasi Kehadiran & Peran", type="primary"):
                    st.success(f"Terima kasih **{user['nama']}**! Anda tercatat pada peran: **{peran}**.")

        with col_side:
            st.markdown("""
                <div class="v10-card" style="display:flex; align-items:center; gap:14px;">
                    <div style="width:60px; height:60px; min-width:60px; border-radius:50%; background:conic-gradient(#1b4d3e 0% 75%, #e6ece9 75% 100%); display:flex; align-items:center; justify-content:center;">
                        <div style="width:44px; height:44px; border-radius:50%; background:white; display:flex; align-items:center; justify-content:center; font-weight:800; font-size:13px; color:#122620;">75%</div>
                    </div>
                    <div>
                        <div style="font-weight:700; font-size:14px; color:#122620;">Progres Kesiapan</div>
                        <div style="font-size:12px; color:#5c6f68;">18 dari 24 slot peran terisi</div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

            st.markdown("""
                <div class="v10-green-card">
                    <div style="display:flex; align-items:center; gap:8px; margin-bottom:6px;">
                        <img src="https://img.icons8.com/fluency/48/info.png" width="22">
                        <span style="font-size:11px; color:#9ec2b6; font-weight:600;">FOKUS MINGGU INI</span>
                    </div>
                    <h4 style="margin:4px 0 8px 0; color:white;">Kerja Bakti Saluran Air</h4>
                    <p style="font-size:12px; color:#d8e8e2; margin-bottom:0;">
                        Antisipasi musim hujan di RT 04. Warga tanpa smartphone sudah diinformasikan lewat Papan Pos Ronda.
                    </p>
                </div>
            """, unsafe_allow_html=True)

    # ==========================================================================
    # HALAMAN 3: LAPOR MASALAH LINGKUNGAN
    # ==========================================================================
    elif active == "Lapor Masalah":
        st.markdown("""
            <div style="font-size:11px; font-weight:700; color:#1b4d3e;">KELEMBAGAAN RESPONSIF</div>
            <h2 style="margin:2px 0 12px 0; font-weight:800; color:#122620;">Lapor & Pantau Masalah Lingkungan</h2>
        """, unsafe_allow_html=True)

        c_l1, c_l2 = st.columns([1, 1.3])
        with c_l1:
            with st.container(border=True):
                st.subheader("Buat Laporan Baru")
                with st.form("form_lapor_v10", border=False):
                    kat = st.selectbox("Kategori Masalah", ["Lampu Jalan Mati", "Selokan Mampet", "Jalan Berlubang", "Sampah Liar"])
                    lok = st.text_input("Detail Lokasi", placeholder="Contoh: Pertigaan Gang Melati")
                    foto = st.file_uploader("Unggah Foto Lapangan", type=["jpg", "png"])
                    if st.form_submit_button("Kirim Laporan", type="primary"):
                        if lok:
                            st.success(f"Laporan oleh **{user['nama']}** terkirim! Pengurus RT akan segera memproses.")
                        else:
                            st.warning("Isi lokasi terlebih dahulu.")

        with c_l2:
            with st.container(border=True):
                st.subheader("Status Tindak Lanjut Pengurus")
                laporan_data = [
                    ("Lampu Jalan Pertigaan Blok B Mati", "Selesai Diperbaiki • Sudah diganti LED baru", "Selesai", "badge-up", "https://img.icons8.com/fluency/48/light-on.png"),
                    ("Selokan Mampet Gang Melati", "Sedang Diproses • Masuk agenda kerja bakti Minggu", "Diproses", "badge-warn", "https://img.icons8.com/fluency/48/maintenance.png"),
                    ("Tutup Gorong-gorong Besi Retak", "Menunggu Pengecekan • Dilaporkan oleh Mas Irsyad", "Menunggu", "badge-high", "https://img.icons8.com/fluency/48/error.png"),
                ]
                for title, desc, st_lbl, b_cls, ico in laporan_data:
                    st.markdown(f"""
                        <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:8px; padding:12px 0; border-bottom:1px solid #edf2f0;">
                            <div style="display:flex; align-items:flex-start; gap:10px;">
                                <img src="{ico}" width="28" style="margin-top:2px;">
                                <div>
                                    <div style="font-weight:700; font-size:13.5px; color:#122620;">{title}</div>
                                    <div style="font-size:12px; color:#5c6f68;">{desc}</div>
                                </div>
                            </div>
                            <span class="{b_cls}">{st_lbl}</span>
                        </div>
                    """, unsafe_allow_html=True)

    # ==========================================================================
    # HALAMAN 4: USULAN MUSYAWARAH
    # ==========================================================================
    elif active == "Usulan Warga":
        st.markdown("""
            <div style="font-size:11px; font-weight:700; color:#1b4d3e;">MUSYAWARAH PARTISIPATIF</div>
            <h2 style="margin:2px 0 12px 0; font-weight:800; color:#122620;">Kotak Usulan Pra-Musyawarah Warga</h2>
        """, unsafe_allow_html=True)

        with st.container(border=True):
            with st.form("form_usul_v10", border=False):
                usul_baru = st.text_input("Tulis Usulan / Ide Baru Anda", placeholder="Contoh: Pengadaan Cermin Cembung di Tikungan")
                if st.form_submit_button("Kirim Usulan", type="primary"):
                    if usul_baru:
                        st.success(f"Usulan '{usul_baru}' ditambahkan ke daftar diskusi warga!")

            st.divider()
            if "v10_vote1" not in st.session_state:
                st.session_state.v10_vote1 = 24
            if "v10_vote2" not in st.session_state:
                st.session_state.v10_vote2 = 19

            u1, u2 = st.columns([4, 1])
            with u1:
                st.markdown("""
                    <div style="display:flex; align-items:flex-start; gap:10px; margin-bottom:6px;">
                        <img src="https://img.icons8.com/fluency/48/idea.png" width="28">
                        <div>
                            <b style="color:#122620; font-size:13.5px;">1. Pemasangan Cermin Cembung di Tikungan Pos Ronda</b><br>
                            <span style='font-size:12px; color:#5c6f68;'>Pengusul: Pak Adi • Status: Masuk Agenda Rapat Sabtu</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            with u2:
                if st.button(f"Dukung ({st.session_state.v10_vote1})", key="v10_b1", type="primary"):
                    st.session_state.v10_vote1 += 1
                    st.rerun()

            st.write("")
            u3, u4 = st.columns([4, 1])
            with u3:
                st.markdown("""
                    <div style="display:flex; align-items:flex-start; gap:10px; margin-bottom:6px;">
                        <img src="https://img.icons8.com/fluency/48/recycle-sign.png" width="28">
                        <div>
                            <b style="color:#122620; font-size:13.5px;">2. Bank Sampah Anorganik Dikelola Karang Taruna</b><br>
                            <span style='font-size:12px; color:#5c6f68;'>Pengusul: Aisyah • Status: Diskusi Warga</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            with u4:
                if st.button(f"Dukung ({st.session_state.v10_vote2})", key="v10_b2", type="primary"):
                    st.session_state.v10_vote2 += 1
                    st.rerun()

    # ==========================================================================
    # HALAMAN 5: KAS & IURAN WARGA
    # ==========================================================================
    elif active == "Kas & Iuran":
        st.markdown("""
            <div style="font-size:11px; font-weight:700; color:#1b4d3e;">TRANSPARANSI & PRIVASI</div>
            <h2 style="margin:2px 0 12px 0; font-weight:800; color:#122620;">Laporan Kas Terbuka & Iuran Warga</h2>
        """, unsafe_allow_html=True)

        r_left, r_right = st.columns([1.7, 1])
        with r_left:
            st.markdown("""
                <div class="v10-card">
                    <div style="font-weight:700; font-size:15px; margin-bottom:4px; color:#122620;">Pemasukan vs Pengeluaran Kas (6 Bulan)</div>
                    <div style="font-size:12px; color:#5c6f68; margin-bottom:14px;">Hijau tua: Pemasukan Iuran • Hijau muda: Pengeluaran Operasional</div>
                    <div style="display:flex; align-items:flex-end; justify-content:space-around; height:120px; border-bottom:1px solid #e6ece9; padding-bottom:6px;">
                        <div style="display:flex; gap:4px; align-items:flex-end;"><div class="bar-anim" style="width:12px; height:70px; background:#1b4d3e; border-radius:4px;"></div><div class="bar-anim" style="width:12px; height:40px; background:#81c784; border-radius:4px;"></div></div>
                        <div style="display:flex; gap:4px; align-items:flex-end;"><div class="bar-anim" style="width:12px; height:85px; background:#1b4d3e; border-radius:4px;"></div><div class="bar-anim" style="width:12px; height:35px; background:#81c784; border-radius:4px;"></div></div>
                        <div style="display:flex; gap:4px; align-items:flex-end;"><div class="bar-anim" style="width:12px; height:65px; background:#1b4d3e; border-radius:4px;"></div><div class="bar-anim" style="width:12px; height:50px; background:#81c784; border-radius:4px;"></div></div>
                        <div style="display:flex; gap:4px; align-items:flex-end;"><div class="bar-anim" style="width:12px; height:95px; background:#1b4d3e; border-radius:4px;"></div><div class="bar-anim" style="width:12px; height:45px; background:#81c784; border-radius:4px;"></div></div>
                        <div style="display:flex; gap:4px; align-items:flex-end;"><div class="bar-anim" style="width:12px; height:105px; background:#1b4d3e; border-radius:4px;"></div><div class="bar-anim" style="width:12px; height:38px; background:#81c784; border-radius:4px;"></div></div>
                        <div style="display:flex; gap:4px; align-items:flex-end;"><div class="bar-anim" style="width:12px; height:110px; background:#1b4d3e; border-radius:4px;"></div><div class="bar-anim" style="width:12px; height:42px; background:#81c784; border-radius:4px;"></div></div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

        with r_right:
            st.markdown("""
                <div class="v10-card">
                    <div style="font-weight:700; font-size:15px; margin-bottom:10px; color:#122620;">Alokasi Penggunaan Kas</div>
                    <div style="display:flex; align-items:center; gap:14px; flex-wrap:wrap;">
                        <div class="donut-v10">
                            <div class="donut-v10-inner">
                                <span style="font-size:15px; font-weight:800; color:#122620;">100%</span>
                                <span style="font-size:9px; color:#5c6f68;">Terbuka</span>
                            </div>
                        </div>
                        <div style="font-size:12px; line-height:1.8; color:#1a2421;">
                            <div><span class="legend-dot" style="background:#1b4d3e;"></span>Kebersihan (42%)</div>
                            <div><span class="legend-dot" style="background:#4caf50;"></span>Fasilitas (26%)</div>
                            <div><span class="legend-dot" style="background:#f4b400;"></span>Dana Sosial (17%)</div>
                            <div><span class="legend-dot" style="background:#e06040;"></span>Karang Taruna (15%)</div>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

        col_i1, col_i2 = st.columns([1, 1.4])
        with col_i1:
            with st.container(border=True):
                st.subheader(f"Tagihan Pribadi: {user['nama']}")
                st.caption("Privasi Terjaga: Status tunggakan hanya dapat dilihat oleh masing-masing warga dan Bendahara RT.")
                st.metric("Iuran Desember 2026", "Rp 25.000", "Status: Belum Lunas")
                metode = st.selectbox("Metode Pembayaran", ["QRIS Kas RT 04", "Tunai ke Bendahara RT"])
                if st.button("Bayar Iuran Sekarang", type="primary"):
                    if "QRIS" in metode:
                        st.image("https://img.icons8.com/fluency/144/qr-code.png", width=130, caption="Scan QRIS Kas RT 04")
                    else:
                        st.success("Konfirmasi bayar tunai dicatat. Silakan serahkan ke Bendahara RT.")

        with col_i2:
            with st.container(border=True):
                st.subheader("Buku Kas Terbuka RT 04")
                df_kas = pd.DataFrame({
                    "Tanggal": ["01 Des 2026", "02 Des 2026", "04 Des 2026", "06 Des 2026"],
                    "Keterangan Transaksi": [
                        "Akumulasi Iuran Warga Minggu ke-1",
                        "Pembelian 3 Lampu LED Jalan & Kabel",
                        "Konsumsi Rapat Koordinasi Pengurus",
                        "Iuran Kas Sosial Warga"
                    ],
                    "Jenis": ["Pemasukan", "Pengeluaran", "Pengeluaran", "Pemasukan"],
                    "Nominal": ["Rp 1.125.000", "Rp 330.000", "Rp 150.000", "Rp 450.000"]
                })
                st.dataframe(df_kas, use_container_width=True, hide_index=True)
