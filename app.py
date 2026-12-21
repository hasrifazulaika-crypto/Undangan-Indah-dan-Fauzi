import base64
from datetime import datetime
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Warkah Undangan • Indah & Fauzi",
    page_icon="👑",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==========================================
# KONFIGURASI UNDANGAN (EDIT DI SINI)
# ==========================================
CONFIG = {
    "salam": "Assalamu'alaikum Warahmatullahi Wabarakatuh",
    "judul_warkah": "Warkah Undangan Pernikahan",
    "mempelai_wanita": "Indah Mardiana Sujana",
    "ayah_wanita": "Endang Sujana",
    "bio_wanita": "Perempuan berhati lembut yang dulu terlalu sering memberi lebih, hingga akhirnya belajar mencintai dirinya sendiri.",
    "mempelai_pria": "Fauzi",
    "ayah_pria": "",  # Isi nama ayah Fauzi di sini jika sudah ada
    "bio_pria": "Lelaki yang hadir bukan sekadar menemani, melainkan menenangkan, menjaga, dan meratukan dengan konsisten.",
    "tanggal_acara": "2027-02-14T09:00:00",
    "tanggal_teks": "Ahad, 14 Februari 2027",
    "waktu_teks": "09.00 – 13.00 WIB",
    "lokasi_nama": "Balai Pertemuan Melayu",
    "lokasi_alamat": "Jl. Sudirman No. 10, Bengkalis",
    "maps_url": "https://maps.google.com/?q=Bengkalis",
    "video_path": "assets/story_3d.mp4",
    "chapters": [
        {
            "bab": "BAB I • HUJAN DI TEPI PANTAI",
            "judul": "Berkali-Kali Salah Berlabuh",
            "cerita": "Indah pernah berkali-kali gagal dalam cinta. Bukan karena kurang tulus, melainkan karena terlalu sering bertahan pada rasa yang tidak membalas.",
            "image": "assets/bab1.jpg",
            "anim": "zoom-in",
            "palette": "linear-gradient(135deg, #1b2d36 0%, #355663 100%)",
            "motif": "🌧️",
        },
        {
            "bab": "BAB II • TEDUH DALAM DOA",
            "judul": "Menutup Pintu yang Melukai",
            "cerita": "Setelah lelah menebak-nebak, Indah memilih rehat. Ia merapikan kepingan luka sambil percaya bahwa Allah menyiapkan tempat pulang yang lebih layak.",
            "image": "assets/bab2.jpg",
            "anim": "pan-right",
            "palette": "linear-gradient(135deg, #2d2638 0%, #5c4b6e 100%)",
            "motif": "🕯️",
        },
        {
            "bab": "BAB III • DATANGNYA PINANGAN RASA",
            "judul": "Bertemu Fauzi",
            "cerita": "Lalu datang Fauzi—tanpa drama yang melelahkan. Hadirnya membawa kepastian, adab, dan rasa aman yang selama ini hanya ada di dalam doa.",
            "image": "assets/bab3.jpg",
            "anim": "zoom-out",
            "palette": "linear-gradient(135deg, #0f3d33 0%, #246b5a 100%)",
            "motif": "🌿",
        },
        {
            "bab": "BAB IV • MAHLIGAI YANG DIRATUKAN",
            "judul": "Dari Luka Menjadi Mahkota",
            "cerita": "Kini langkah yang dulu ragu itu disambut dengan penuh kemuliaan. Indah bukan lagi sekadar pilihan, melainkan ratu yang dijaga sepenuh hati.",
            "image": "assets/bab4.jpg",
            "anim": "pan-left",
            "palette": "linear-gradient(135deg, #3b2a12 0%, #8c6623 100%)",
            "motif": "👑",
        },
    ],
}


def img_to_data_uri(path_str: str) -> str | None:
    p = Path(path_str)
    if not p.exists() or not p.is_file():
        return None
    ext = p.suffix.lower().lstrip(".")
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
    encoded = base64.b64encode(p.read_bytes()).decode("utf-8")
    return f"data:{mime};base64,{encoded}"


def nama_wanita_lengkap() -> str:
    ayah = CONFIG["ayah_wanita"].strip()
    return f'{CONFIG["mempelai_wanita"]} binti {ayah}' if ayah else CONFIG["mempelai_wanita"]


def nama_pria_lengkap() -> str:
    ayah = CONFIG["ayah_pria"].strip()
    return f'{CONFIG["mempelai_pria"]} bin {ayah}' if ayah else CONFIG["mempelai_pria"]


guest_name = st.query_params.get("to", "Tamu Undangan")

if "opened" not in st.session_state:
    st.session_state.opened = False
if "ucapan_list" not in st.session_state:
    st.session_state.ucapan_list = [
        {
            "nama": "Keluarga Besar",
            "kehadiran": "Hadir",
            "pesan": "Tahniah Indah & Fauzi. Semoga menjadi keluarga sakinah, mawaddah, wa rahmah.",
        }
    ]

# ==========================================
# GAYA MELAYU (SONGKet, EMAS, EMERALD)
# ==========================================
st.markdown(
    """
    <style>
        #MainMenu, footer, header {visibility: hidden;}
        .stApp {
            background-color: #f6efe2;
            background-image:
                radial-gradient(circle at 20% 15%, rgba(201, 162, 78, 0.16), transparent 40%),
                radial-gradient(circle at 85% 80%, rgba(15, 61, 51, 0.12), transparent 45%),
                repeating-linear-gradient(
                    45deg,
                    rgba(201, 162, 78, 0.05) 0px,
                    rgba(201, 162, 78, 0.05) 2px,
                    transparent 2px,
                    transparent 14px
                );
            color: #1b2a26;
        }
        .block-container {
            max-width: 860px;
            padding-top: 1.8rem;
            padding-bottom: 4rem;
        }
        .malay-card {
            background: #fdfaf3;
            border: 2px solid #c9a24e;
            outline: 5px solid rgba(15, 61, 51, 0.12);
            border-radius: 18px;
            padding: 30px 26px;
            margin-bottom: 24px;
            box-shadow: 0 14px 34px rgba(15, 61, 51, 0.12);
            position: relative;
        }
        .malay-tag {
            display: inline-block;
            background: #0f3d33;
            color: #f3d78c;
            border: 1px solid #c9a24e;
            padding: 5px 16px;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            margin-bottom: 10px;
        }
        .malay-title {
            font-family: Georgia, "Times New Roman", serif;
            font-size: 2.15rem;
            font-weight: 700;
            color: #0f3d33;
            line-height: 1.25;
            margin: 6px 0;
        }
        .gold-divider {
            height: 2px;
            width: 150px;
            margin: 14px auto;
            background: linear-gradient(90deg, transparent, #c9a24e, transparent);
        }
        .couple-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 18px;
            margin-top: 14px;
        }
        .couple-box {
            background: #f7f1e3;
            border: 1.5px solid #d4b46a;
            border-radius: 14px;
            padding: 20px;
            text-align: center;
        }
        .story-frame {
            position: relative;
            width: 100%;
            height: 290px;
            border-radius: 14px;
            overflow: hidden;
            border: 2px solid #c9a24e;
            margin-bottom: 14px;
        }
        .story-img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
        .anim-zoom-in { animation: zoomIn 12s ease-in-out infinite alternate; }
        .anim-zoom-out { animation: zoomOut 12s ease-in-out infinite alternate; }
        .anim-pan-right { animation: panRight 12s ease-in-out infinite alternate; }
        .anim-pan-left { animation: panLeft 12s ease-in-out infinite alternate; }

        @keyframes zoomIn {
            from { transform: scale(1.0); }
            to   { transform: scale(1.14); }
        }
        @keyframes zoomOut {
            from { transform: scale(1.15); }
            to   { transform: scale(1.01); }
        }
        @keyframes panRight {
            from { transform: scale(1.12) translateX(-4%); }
            to   { transform: scale(1.12) translateX(4%); }
        }
        @keyframes panLeft {
            from { transform: scale(1.12) translateX(4%); }
            to   { transform: scale(1.12) translateX(-4%); }
        }

        .story-placeholder {
            width: 100%;
            height: 100%;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            color: #fdf5e2;
            text-align: center;
            padding: 20px;
            animation: zoomIn 10s ease-in-out infinite alternate;
        }
        div.stButton > button {
            background: linear-gradient(135deg, #0f3d33 0%, #1c5c4d 100%);
            color: #f6dc96;
            border: 1.5px solid #c9a24e;
            border-radius: 999px;
            padding: 0.75rem 2rem;
            font-weight: 700;
            letter-spacing: 0.05em;
            width: 100%;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# 1. SAMPUL UNDANGAN MELAYU
# ==========================================
if not st.session_state.opened:
    st.markdown(
        f"""
        <div class="malay-card" style="text-align:center; padding: 44px 26px; margin-top: 4vh;">
            <div class="malay-tag">✦ {CONFIG["judul_warkah"].upper()} ✦</div>
            <div style="font-family:Georgia,serif; color:#7a5c1e; font-size:1rem; margin-top:6px;">
                {CONFIG["salam"]}
            </div>
            <div class="gold-divider"></div>
            <div class="malay-title">{CONFIG["mempelai_wanita"]} &amp; {CONFIG["mempelai_pria"]}</div>
            <div style="color:#4b5e57; font-size:0.95rem; margin-top:10px;">Kepada Yth. Tamu Kehormatan</div>
            <div style="font-family:Georgia,serif; font-size:1.45rem; font-weight:700; color:#0f3d33; margin:4px 0 18px 0;">
                {guest_name}
            </div>
            <div style="font-size:0.9rem; color:#6b5b3e;">
                {CONFIG["tanggal_teks"]} • {CONFIG["lokasi_nama"]}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Buka Warkah Undangan"):
        st.session_state.opened = True
        st.rerun()
    st.stop()

# ==========================================
# 2. PENGENALAN MEMPELAI
# ==========================================
st.markdown(
    f"""
    <div class="malay-card" style="text-align:center;">
        <div class="malay-tag">PENGENALAN MEMPELAI</div>
        <div style="font-family:Georgia,serif; color:#7a5c1e; font-size:1rem;">{CONFIG["salam"]}</div>
        <p style="color:#3c4d47; max-width:640px; margin:10px auto 0 auto; line-height:1.65;">
            Dengan memohon rahmat dan ridho Allah SWT, kami mengundang <b>{guest_name}</b> untuk hadir
            menyaksikan penyatuan dua jiwa yang telah menempuh perjalanan panjang.
        </p>
        <div class="gold-divider"></div>
        <div class="couple-grid">
            <div class="couple-box">
                <div style="font-size:0.78rem; letter-spacing:0.12em; color:#8a671f; font-weight:700;">MEMPELAI WANITA</div>
                <div style="font-family:Georgia,serif; font-size:1.3rem; font-weight:700; color:#0f3d33; margin:6px 0;">
                    {nama_wanita_lengkap()}
                </div>
                <p style="font-size:0.9rem; color:#43534d; line-height:1.55; margin:0;">
                    {CONFIG["bio_wanita"]}
                </p>
            </div>
            <div class="couple-box">
                <div style="font-size:0.78rem; letter-spacing:0.12em; color:#8a671f; font-weight:700;">MEMPELAI PRIA</div>
                <div style="font-family:Georgia,serif; font-size:1.3rem; font-weight:700; color:#0f3d33; margin:6px 0;">
                    {nama_pria_lengkap()}
                </div>
                <p style="font-size:0.9rem; color:#43534d; line-height:1.55; margin:0;">
                    {CONFIG["bio_pria"]}
                </p>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# 3. KISAH HIDUP (GAMBAR DIANIMASIKAN)
# ==========================================
st.markdown('<div class="malay-card">', unsafe_allow_html=True)
st.markdown(
    '<div style="text-align:center;"><div class="malay-tag">HIKAYAT CINTA • ANIMASI GAMBAR</div>'
    '<div class="malay-title" style="font-size:1.7rem;">Dari Luka Menjadi Mahkota</div></div>',
    unsafe_allow_html=True,
)

for ch in CONFIG["chapters"]:
    data_uri = img_to_data_uri(ch["image"])
    if data_uri:
        media_html = f'<img src="{data_uri}" class="story-img anim-{ch["anim"]}" alt="{ch["judul"]}" />'
    else:
        media_html = f"""
        <div class="story-placeholder" style="background:{ch["palette"]};">
            <div style="font-size:2.4rem;">{ch["motif"]}</div>
            <div style="font-family:Georgia,serif; font-size:1.15rem; font-weight:700; margin-top:6px;">{ch["judul"]}</div>
            <div style="font-size:0.82rem; opacity:0.88; margin-top:6px;">
                Upload gambar ke <b>{ch["image"]}</b> agar otomatis dianimasikan di sini
            </div>
        </div>
        """

    st.markdown(
        f"""
        <div style="margin-top:22px; padding-bottom:18px; border-bottom:1px dashed #d4b46a;">
            <div style="font-size:0.78rem; font-weight:700; letter-spacing:0.1em; color:#8a671f; margin-bottom:8px;">
                {ch["bab"]}
            </div>
            <div class="story-frame">{media_html}</div>
            <div style="font-family:Georgia,serif; font-size:1.25rem; font-weight:700; color:#0f3d33;">
                {ch["judul"]}
            </div>
            <p style="color:#3c4d47; line-height:1.65; margin:6px 0 0 0;">{ch["cerita"]}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

video_file = Path(CONFIG["video_path"])
if video_file.exists():
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**🎬 Cuplikan Film 3D Tambahan**")
    st.video(str(video_file))
st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# 4. WAKTU, TEMPAT & HITUNG MUNDUR
# ==========================================
sisa_hari = max((datetime.fromisoformat(CONFIG["tanggal_acara"]) - datetime.now()).days, 0)
st.markdown(
    f"""
    <div class="malay-card" style="text-align:center;">
        <div class="malay-tag">MAJLIS RESEPSI</div>
        <div class="malay-title" style="font-size:1.65rem;">{CONFIG["tanggal_teks"]}</div>
        <p style="margin:6px 0; color:#3c4d47;"><b>Waktu:</b> {CONFIG["waktu_teks"]}</p>
        <p style="margin:6px 0; color:#3c4d47;"><b>Lokasi:</b> {CONFIG["lokasi_nama"]} — {CONFIG["lokasi_alamat"]}</p>
        <div style="display:inline-block; margin:14px 0; padding:10px 22px; border-radius:12px; background:#0f3d33; color:#f6dc96; font-weight:700;">
            ⏳ {sisa_hari} Hari Menuju Hari Bahagia
        </div>
        <br>
        <a href="{CONFIG["maps_url"]}" target="_blank"
           style="display:inline-block; margin-top:6px; text-decoration:none; background:#c9a24e; color:#0f3d33; padding:10px 24px; border-radius:999px; font-weight:700;">
           📍 Penunjuk Arah (Maps)
        </a>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# 5. UCAPAN & DOA
# ==========================================
st.markdown('<div class="malay-card">', unsafe_allow_html=True)
st.markdown('<div class="malay-tag">BUKU TAMU & DOA</div>', unsafe_allow_html=True)
with st.form("buku_tamu", clear_on_submit=True):
    nama = st.text_input("Nama", value="" if guest_name == "Tamu Undangan" else guest_name)
    hadir = st.selectbox("Konfirmasi Kehadiran", ["Hadir", "Masih Ragu", "Tidak Bisa Hadir"])
    doa = st.text_area("Titipan Doa & Ucapan")
    kirim = st.form_submit_button("Kirim Doa")
    if kirim:
        if nama.strip() and doa.strip():
            st.session_state.ucapan_list.insert(0, {"nama": nama.strip(), "kehadiran": hadir, "pesan": doa.strip()})
            st.success("Doa telah tercatat.")
        else:
            st.warning("Lengkapi nama dan doa terlebih dahulu.")

for item in st.session_state.ucapan_list:
    st.markdown(
        f"""
        <div style="background:#f7f1e3; border:1px solid #d4b46a; border-radius:12px; padding:12px 16px; margin-top:10px;">
            <b>{item["nama"]}</b>
            <span style="font-size:0.78rem; background:#0f3d33; color:#f6dc96; padding:2px 9px; border-radius:999px; margin-left:6px;">
                {item["kehadiran"]}
            </span>
            <div style="color:#3c4d47; margin-top:6px;">{item["pesan"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
st.markdown("</div>", unsafe_allow_html=True)
