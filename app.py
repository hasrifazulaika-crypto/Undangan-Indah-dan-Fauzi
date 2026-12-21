import base64
from datetime import datetime
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="Save The Date • Indah & Fauzi",
    page_icon="👑",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ==========================================
# KONFIGURASI UNDANGAN (EDIT DI SINI)
# ==========================================
CONFIG = {
    "judul_singkat": "Save the Date",
    "mempelai_wanita": "Indah Mardiana Sujana",
    "ortu_wanita": "Putri dari Bapak Endang Sujana",
    "bio_wanita": "Berkali-kali gagal dalam cinta, namun tak pernah berhenti mendoakan kebaikan.",
    "foto_wanita": "assets/mempelai_wanita.jpg",
    "mempelai_pria": "Fauzi",
    "ortu_pria": "Putra dari (isi nama ayah Fauzi)",
    "bio_pria": "Hadir menyembuhkan luka dan meratukan dengan adab serta ketulusan.",
    "foto_pria": "assets/mempelai_pria.jpg",
    "tanggal_akad": "Ahad, 14 Februari 2027 • 08.00 WIB",
    "tanggal_resepsi": "Ahad, 14 Februari 2027 • 10.00 – 15.00 WIB",
    "tanggal_hitung": "2027-02-14T08:00:00",
    "lokasi_nama": "Balai Adat Melayu",
    "lokasi_alamat": "Jl. Sudirman No. 10, Bengkalis",
    "maps_url": "https://maps.google.com/?q=Bengkalis",
    "music_title": "Titik Nadir",
    "music_file": "assets/titik_nadir.mp3",
    "music_url": "",  # Opsional jika pakai link MP3 langsung
    "ayat_arab": "وَمِنْ آيَاتِهِ أَنْ خَلَقَ لَكُم مِّنْ أَنفُسِكُمْ أَزْوَاجًا لِّتَسْكُنُوا إِلَيْهَا",
    "ayat_arti": "“Dan di antara tanda-tanda (kebesaran)-Nya ialah Dia menciptakan pasangan-pasangan untukmu dari jenismu sendiri, agar kamu cenderung dan merasa tenteram kepadanya, dan Dia menjadikan di antaramu rasa kasih dan sayang. (QS. Ar-Rum: 21)”",
    "chapters": [
        {
            "bab": "01 • Luka Lama",
            "judul": "Pernah Gagal Berkali-Kali",
            "cerita": "Indah tahu rasanya bertahan sendirian dan pulang membawa kecewa.",
            "img": "assets/galeri_1.jpg",
        },
        {
            "bab": "02 • Titik Balik",
            "judul": "Menyerahkan Semua ke Doa",
            "cerita": "Di titik nadir, ia memilih berhenti mengemis rasa.",
            "img": "assets/galeri_2.jpg",
        },
        {
            "bab": "03 • Diratukan",
            "judul": "Datangnya Fauzi",
            "cerita": "Bukan sekadar janji, tapi perlakuan yang menenangkan setiap hari.",
            "img": "assets/galeri_3.jpg",
        },
        {
            "bab": "04 • Pelaminan",
            "judul": "Menuju Akad & Resepsi",
            "cerita": "Akhirnya tiba di hari yang dulu hanya berani dibayangkan.",
            "img": "assets/galeri_4.jpg",
        },
    ],
}


def img_uri(path_str: str) -> str | None:
    p = Path(path_str)
    if not p.exists() or not p.is_file():
        return None
    ext = p.suffix.lower().lstrip(".")
    mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"


def audio_uri() -> str | None:
    p = Path(CONFIG["music_file"])
    if p.exists() and p.is_file():
        return f"data:audio/mpeg;base64,{base64.b64encode(p.read_bytes()).decode()}"
    if CONFIG["music_url"].strip():
        return CONFIG["music_url"].strip()
    return None


guest_name = st.query_params.get("to", "Tamu Undangan")
if "opened" not in st.session_state:
    st.session_state.opened = False
if "ucapan" not in st.session_state:
    st.session_state.ucapan = [
        {"nama": "Sahabat", "hadir": "Hadir", "pesan": "MasyaAllah, akhirnya Indah diratukan. Samawa ya!"}
    ]

# ==========================================
# GAYA MELAYU MERAH MARUN + EMAS (9:16 FEEL)
# ==========================================
st.markdown(
    """
    <style>
        #MainMenu, footer, header {visibility: hidden;}
        .stApp {
            background: radial-gradient(circle at top, #5c1220 0%, #2d0710 55%, #160308 100%);
            color: #fff6e5;
        }
        .block-container {
            max-width: 460px;
            padding-top: 1rem;
            padding-bottom: 3rem;
        }
        .frame-916 {
            background:
                linear-gradient(180deg, rgba(44, 7, 16, 0.88), rgba(24, 3, 9, 0.96)),
                repeating-linear-gradient(45deg, rgba(226, 182, 89, 0.08) 0 2px, transparent 2px 14px);
            border: 2px solid #dfb65b;
            outline: 4px solid rgba(223, 182, 91, 0.2);
            border-radius: 26px;
            padding: 24px 18px;
            margin-bottom: 18px;
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.55);
            text-align: center;
        }
        .gold-script {
            font-family: Georgia, "Times New Roman", serif;
            color: #f5d78e;
            text-shadow: 0 4px 18px rgba(0, 0, 0, 0.65);
        }
        .songket-arch {
            border: 2px solid #dfb65b;
            border-radius: 190px 190px 18px 18px;
            padding: 24px 14px;
            background: linear-gradient(180deg, rgba(110, 18, 36, 0.72), rgba(45, 7, 16, 0.92));
            margin: 12px 0;
        }
        .portrait-box {
            width: 100%;
            height: 310px;
            border-radius: 18px;
            overflow: hidden;
            border: 2px solid #dfb65b;
            position: relative;
            background: #3b0b16;
        }
        .portrait-img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            animation: kenburns 11s ease-in-out infinite alternate;
        }
        @keyframes kenburns {
            from { transform: scale(1.0) translateY(0%); }
            to   { transform: scale(1.13) translateY(-3%); }
        }
        .date-box {
            background: rgba(110, 18, 36, 0.55);
            border: 1px solid rgba(223, 182, 91, 0.65);
            border-radius: 16px;
            padding: 14px;
            margin: 10px 0;
        }
        .h-scroll {
            display: flex;
            gap: 12px;
            overflow-x: auto;
            scroll-snap-type: x mandatory;
            padding-bottom: 10px;
            -webkit-overflow-scrolling: touch;
        }
        .h-card {
            flex: 0 0 78%;
            scroll-snap-align: center;
            background: #2b0710;
            border: 1.5px solid #dfb65b;
            border-radius: 18px;
            overflow: hidden;
            text-align: left;
        }
        .h-card img {
            width: 100%;
            height: 220px;
            object-fit: cover;
            display: block;
            animation: kenburns 12s ease-in-out infinite alternate;
        }
        .h-placeholder {
            width: 100%;
            height: 220px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: linear-gradient(135deg, #6e1224, #2a060e);
            color: #f5d78e;
            font-size: 2.2rem;
        }
        div.stButton > button {
            width: 100%;
            border-radius: 999px;
            background: linear-gradient(135deg, #dfb65b, #b6842c);
            color: #24040b;
            font-weight: 800;
            border: none;
            padding: 0.72rem 1.2rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# 1. COVER (SAVE THE DATE ALA REELS/SHORTS)
# ==========================================
if not st.session_state.opened:
    st.markdown(
        f"""
        <div class="frame-916" style="margin-top: 2vh;">
            <div class="songket-arch">
                <div style="font-size:0.75rem; letter-spacing:0.18em; color:#f5d78e;">ADAT MELAYU • MARUN &amp; EMAS</div>
                <div class="gold-script" style="font-size:2.2rem; font-style:italic; margin:8px 0;">{CONFIG["judul_singkat"]}</div>
                <div style="font-size:1rem; color:#ffe9be; font-weight:600;">{CONFIG["tanggal_akad"]}</div>
                <div style="margin:18px 0 6px 0; font-family:Georgia,serif; font-size:1.7rem; color:#fff6e5; font-weight:700;">
                    {CONFIG["mempelai_wanita"]}<br>
                    <span style="color:#dfb65b; font-size:1.25rem;">&amp;</span><br>
                    {CONFIG["mempelai_pria"]}
                </div>
                <div style="margin-top:16px; font-size:0.85rem; color:#e7cfa0;">Kepada Yth.</div>
                <div style="font-size:1.15rem; font-weight:700; color:#f5d78e;">{guest_name}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Buka Undangan & Putar Titik Nadir"):
        st.session_state.opened = True
        st.rerun()
    st.stop()

# ==========================================
# BACKSONG TITIK NADIR
# ==========================================
audio_src = audio_uri()
with st.container():
    st.markdown(
        f'<div class="frame-916" style="padding:12px 16px;">'
        f'<div style="font-size:0.85rem; color:#f5d78e; font-weight:700;">🎵 Backsong: {CONFIG["music_title"]}</div>',
        unsafe_allow_html=True,
    )
    if audio_src:
        st.audio(audio_src, format="audio/mp3", loop=True)
    else:
        st.caption("Upload file MP3 ke assets/titik_nadir.mp3 agar lagu Titik Nadir bisa diputar.")
    st.markdown("</div>", unsafe_allow_html=True)

# ==========================================
# 2. AYAT QS. AR-RUM: 21
# ==========================================
st.markdown(
    f"""
    <div class="frame-916">
        <div class="songket-arch" style="padding:20px 14px;">
            <div class="gold-script" style="font-size:1.45rem; margin-bottom:10px;">Q.S. Ar-Rum : 21</div>
            <div style="font-size:1.25rem; color:#fff6e5; margin-bottom:10px; line-height:1.9;">{CONFIG["ayat_arab"]}</div>
            <div style="font-size:0.86rem; color:#f1dcb0; line-height:1.6;">{CONFIG["ayat_arti"]}</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# 3. PERKENALAN MEMPELAI (GAYA VIDEO ANIMASI)
# ==========================================
def render_mempelai(label: str, nama: str, ortu: str, bio: str, foto_path: str, emoji: str):
    uri = img_uri(foto_path)
    media = (
        f'<img src="{uri}" class="portrait-img" alt="{nama}" />'
        if uri
        else f'<div style="height:100%;display:flex;align-items:center;justify-content:center;font-size:3.2rem;color:#f5d78e;">{emoji}</div>'
    )
    st.markdown(
        f"""
        <div class="frame-916">
            <div style="font-size:0.75rem; letter-spacing:0.16em; color:#f5d78e; font-weight:700; margin-bottom:8px;">{label}</div>
            <div class="portrait-box">{media}</div>
            <div class="gold-script" style="font-size:1.55rem; font-weight:700; margin-top:12px;">{nama}</div>
            <div style="font-size:0.86rem; color:#ffe6b8; margin-bottom:6px;">{ortu}</div>
            <div style="font-size:0.88rem; color:#ecdcc0; line-height:1.55;">{bio}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

render_mempelai(
    "MEMPELAI WANITA",
    CONFIG["mempelai_wanita"],
    CONFIG["ortu_wanita"],
    CONFIG["bio_wanita"],
    CONFIG["foto_wanita"],
    "👸🏽",
)
render_mempelai(
    "MEMPELAI PRIA",
    CONFIG["mempelai_pria"],
    CONFIG["ortu_pria"],
    CONFIG["bio_pria"],
    CONFIG["foto_pria"],
    "🤴🏽",
)

# ==========================================
# 4. TANGGAL AKAD & RESEPSI
# ==========================================
sisa = max((datetime.fromisoformat(CONFIG["tanggal_hitung"]) - datetime.now()).days, 0)
st.markdown(
    f"""
    <div class="frame-916">
        <div class="gold-script" style="font-size:1.4rem; font-weight:700;">Akad &amp; Resepsi</div>
        <div class="date-box">
            <div style="font-size:0.78rem; color:#f5d78e; letter-spacing:0.12em;">AKAD NIKAH</div>
            <div style="font-size:1rem; font-weight:700; color:#fff6e5;">{CONFIG["tanggal_akad"]}</div>
        </div>
        <div class="date-box">
            <div style="font-size:0.78rem; color:#f5d78e; letter-spacing:0.12em;">RESEPSI MELAYU</div>
            <div style="font-size:1rem; font-weight:700; color:#fff6e5;">{CONFIG["tanggal_resepsi"]}</div>
        </div>
        <div style="font-size:0.9rem; color:#ecdcc0; margin-top:8px;">
            <b>{CONFIG["lokasi_nama"]}</b><br>{CONFIG["lokasi_alamat"]}
        </div>
        <div style="margin-top:12px; font-weight:800; color:#f5d78e;">⏳ {sisa} Hari Menuju Hari Bahagia</div>
        <a href="{CONFIG["maps_url"]}" target="_blank"
           style="display:inline-block; margin-top:10px; padding:9px 20px; border-radius:999px; background:#dfb65b; color:#24040b; text-decoration:none; font-weight:800; font-size:0.86rem;">
           📍 Buka Lokasi Maps
        </a>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# 5. KISAH (GULIR KE BAWAH) + GALERI GESER SAMPING
# ==========================================
st.markdown(
    '<div class="frame-916"><div class="gold-script" style="font-size:1.35rem; font-weight:700; margin-bottom:10px;">'
    'Galeri Kisah • Geser ke Samping 👉</div><div class="h-scroll">',
    unsafe_allow_html=True,
)
cards_html = []
for ch in CONFIG["chapters"]:
    uri = img_uri(ch["img"])
    media = f'<img src="{uri}" alt="{ch["judul"]}" />' if uri else '<div class="h-placeholder">👑</div>'
    cards_html.append(
        f"""
        <div class="h-card">
            {media}
            <div style="padding:12px;">
                <div style="font-size:0.72rem; color:#f5d78e; font-weight:700;">{ch["bab"]}</div>
                <div style="font-size:1rem; font-weight:700; color:#fff6e5;">{ch["judul"]}</div>
                <div style="font-size:0.82rem; color:#e5d3b0; margin-top:4px;">{ch["cerita"]}</div>
            </div>
        </div>
        """
    )
st.markdown("".join(cards_html) + "</div></div>", unsafe_allow_html=True)

# ==========================================
# 6. UCAPAN & DOA
# ==========================================
st.markdown('<div class="frame-916" style="text-align:left;">', unsafe_allow_html=True)
st.markdown('<div class="gold-script" style="font-size:1.25rem; font-weight:700; text-align:center;">Ucapan &amp; Doa</div>', unsafe_allow_html=True)
with st.form("doa_form", clear_on_submit=True):
    nama_t = st.text_input("Nama", value="" if guest_name == "Tamu Undangan" else guest_name)
    hadir_t = st.selectbox("Kehadiran", ["Hadir", "Masih Ragu", "Tidak Bisa Hadir"])
    pesan_t = st.text_area("Doa untuk Indah & Fauzi")
    if st.form_submit_button("Kirim Ucapan"):
        if nama_t.strip() and pesan_t.strip():
            st.session_state.ucapan.insert(0, {"nama": nama_t.strip(), "hadir": hadir_t, "pesan": pesan_t.strip()})
            st.success("Terkirim!")

for u in st.session_state.ucapan:
    st.markdown(
        f'<div style="background:rgba(255,246,229,0.08); border:1px solid rgba(223,182,91,0.45); border-radius:12px; padding:10px 12px; margin-top:8px;">'
        f'<b>{u["nama"]}</b> <span style="color:#f5d78e; font-size:0.78rem;">• {u["hadir"]}</span>'
        f'<div style="font-size:0.88rem; color:#f3e5cb; margin-top:4px;">{u["pesan"]}</div></div>',
        unsafe_allow_html=True,
    )
st.markdown("</div>", unsafe_allow_html=True)
