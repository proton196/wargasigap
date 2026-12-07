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
            if st.button("Lihat Data Warga ➔", key="card_btn_1"):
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
