import streamlit as st
from pathlib import Path
from datetime import datetime

st.set_page_config(
    page_title="Undangan Digital - Indah & Fauzi",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==========================================
# KONFIGURASI UNDANGAN (EDIT SESUAI KEBUTUHAN)
# ==========================================
CONFIG = {
    "judul_acara": "Dari Luka Menjadi Takdir",
    "mempelai_wanita": "Indah Mardiana Sujana",
    "ayah_wanita": "Endang Sujana",
    "mempelai_pria": "Fauzi",
    "ayah_pria": "",  # Isi bin/nama ayah Fauzi di sini kalau sudah ada
    "subjudul": "Kisah tentang hati yang pernah berkali-kali patah, hingga akhirnya diratukan.",
    "tanggal_acara": "2027-02-14T09:00:00",
    "tanggal_teks": "Minggu, 14 Februari 2027",
    "waktu_teks": "09.00 - 13.00 WIB",
    "lokasi_nama": "Gedung Serbaguna Harmoni",
    "lokasi_alamat": "Jl. Sudirman No. 10, Bengkalis",
    "maps_url": "https://maps.google.com/?q=Bengkalis",
    "video_path": "assets/story_3d.mp4",
    "chapters": [
        {
            "bab": "BAB 01 • PERNAH BERJUANG SENDIRIAN",
            "judul": "Berkali-Kali Salah Memilih",
            "cerita": "Indah bukan orang yang setengah hati saat mencintai. Justru karena terlalu tulus, ia berkali-kali pulang dengan luka—menunggu kabar yang tak pasti, mengalah demi bertahan, dan belajar menelan kecewa sendirian.",
            "emoji": "🌧️",
        },
        {
            "bab": "BAB 02 • TITIK BALIK",
            "judul": "Belajar Berdamai dengan Luka",
            "cerita": "Sempat terlintas ragu apakah cinta yang sehat itu benar-benar ada untuknya. Indah mulai menutup pintu dengan pelan, bukan karena membenci cinta, tapi karena lelah terus-menerus mengemis rasa aman.",
            "emoji": "🕯️",
        },
        {
            "bab": "BAB 03 • PERTEMUAN YANG MEMULIAKAN",
            "judul": "Datangnya Fauzi",
            "cerita": "Lalu hadir Fauzi—bukan dengan janji muluk, melainkan dengan konsistensi. Ia tidak membuat Indah menebak-nebak, tidak membiarkannya berjuang sendirian, dan perlahan menyembuhkan bagian yang dulu retak.",
            "emoji": "✨",
        },
        {
            "bab": "BAB 04 • DIRATUKAN SEPENUH HATI",
            "judul": "Rumah yang Sesungguhnya",
            "cerita": "Di sisi Fauzi, Indah akhirnya tahu rasanya diratukan: didengarkan, dijaga, dihormati, dan dicintai tanpa syarat. Kini keduanya melangkah ke pelaminan untuk menulis kisah yang tak lagi perlu disembunyikan.",
            "emoji": "👑",
        },
    ],
}

def format_nama_pria() -> str:
    if CONFIG["ayah_pria"].strip():
        return f'{CONFIG["mempelai_pria"]} bin {CONFIG["ayah_pria"].strip()}'
    return CONFIG["mempelai_pria"]

def format_nama_wanita() -> str:
    if CONFIG["ayah_wanita"].strip():
        return f'{CONFIG["mempelai_wanita"]} binti {CONFIG["ayah_wanita"].strip()}'
    return CONFIG["mempelai_wanita"]

guest_name = st.query_params.get("to", "Tamu Undangan")

if "opened" not in st.session_state:
    st.session_state.opened = False
if "ucapan_list" not in st.session_state:
    st.session_state.ucapan_list = [
        {
            "nama": "Sahabat Dekat",
            "kehadiran": "Hadir",
            "pesan": "Terharu banget lihat Indah akhirnya ketemu laki-laki yang beneran ngeratujin. Samawa ya Indah & Fauzi!",
        }
    ]

st.markdown(
    """
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        .stApp {
            background: linear-gradient(160deg, #fcebf1 0%, #eaf4ff 52%, #f6f1ff 100%);
            color: #2f3542;
        }
        .block-container {
            max-width: 820px;
            padding-top: 2rem;
            padding-bottom: 4rem;
        }
        .glass-card {
            background: rgba(255, 255, 255, 0.80);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.92);
            border-radius: 24px;
            padding: 28px;
            margin-bottom: 24px;
            box-shadow: 0 12px 32px rgba(99, 110, 145, 0.12);
        }
        .badge {
            display: inline-block;
            background: #fce4ec;
            color: #ad1457;
            padding: 6px 14px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            margin-bottom: 12px;
        }
        .hero-title {
            font-size: 2.2rem;
            font-weight: 800;
            color: #1e293b;
            margin: 6px 0;
            line-height: 1.25;
        }
        .parent-note {
            font-size: 0.95rem;
            color: #475569;
            margin-top: 4px;
        }
        .story-step {
            border-left: 4px solid #f48fb1;
            padding-left: 16px;
            margin-bottom: 20px;
        }
        .scene-3d-wrap {
            perspective: 1000px;
            display: flex;
            justify-content: center;
            margin: 18px 0 8px 0;
        }
        .scene-3d-card {
            width: 100%;
            min-height: 220px;
            border-radius: 20px;
            background: linear-gradient(135deg, #271b3d 0%, #5c2d50 55%, #b56576 100%);
            color: #fff8fa;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            padding: 28px;
            transform-style: preserve-3d;
            animation: float3d 6s ease-in-out infinite;
            box-shadow: 0 20px 40px rgba(39, 27, 61, 0.25);
        }
        @keyframes float3d {
            0%   { transform: rotateY(-6deg) rotateX(3deg) translateY(0px); }
            50%  { transform: rotateY(6deg) rotateX(-3deg) translateY(-8px); }
            100% { transform: rotateY(-6deg) rotateX(3deg) translateY(0px); }
        }
        div.stButton > button {
            background: linear-gradient(90deg, #e07a9f, #7fb3f5);
            color: white;
            border: none;
            border-radius: 999px;
            padding: 0.72rem 2rem;
            font-weight: 700;
            width: 100%;
            box-shadow: 0 8px 20px rgba(127, 179, 245, 0.35);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

nama_wanita_lengkap = format_nama_wanita()
nama_pria_lengkap = format_nama_pria()

# ==========================================
# COVER
# ==========================================
if not st.session_state.opened:
    st.markdown(
        f"""
        <div class="glass-card" style="text-align:center; padding: 48px 28px; margin-top: 5vh;">
            <div class="badge">UNDANGAN DIGITAL • FILM PENDEK 3D</div>
            <div style="font-size:0.95rem; color:#64748b;">Kepada Yth.</div>
            <div style="font-size:1.35rem; font-weight:700; color:#334155; margin:4px 0 18px 0;">{guest_name}</div>
            <div class="hero-title">{CONFIG["mempelai_wanita"]} &amp; {CONFIG["mempelai_pria"]}</div>
            <p style="color:#475569; font-size:1rem; margin-bottom:22px;">{CONFIG["subjudul"]}</p>
            <div class="scene-3d-wrap">
                <div class="scene-3d-card" style="min-height:170px;">
                    <div style="font-size:2.3rem; margin-bottom:8px;">👑🎬</div>
                    <div style="font-size:1.15rem; font-weight:700;">{CONFIG["judul_acara"]}</div>
                    <div style="font-size:0.88rem; opacity:0.9; margin-top:4px;">{CONFIG["tanggal_teks"]}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Buka Undangan & Tonton Kisahnya"):
        st.session_state.opened = True
        st.rerun()
    st.stop()

# ==========================================
# KONTEN UTAMA
# ==========================================
st.markdown(
    f"""
    <div class="glass-card" style="text-align:center;">
        <div class="badge">THE SHORT FILM</div>
        <div class="hero-title">{nama_wanita_lengkap}</div>
        <div style="font-size:1.25rem; font-weight:700; color:#ad1457; margin:4px 0;">&amp;</div>
        <div class="hero-title">{nama_pria_lengkap}</div>
        <p class="parent-note" style="margin-top:12px;">
            Hai <b>{guest_name}</b>, terima kasih telah hadir menyaksikan kisah yang akhirnya berujung bahagia.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# 1. PEMUTAR FILM 3D
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.subheader("🎥 Film Singkat 3D")
video_file = Path(CONFIG["video_path"])
if video_file.exists():
    st.video(str(video_file))
    st.caption("Putar film animasi 3D kisah Indah & Fauzi.")
else:
    st.markdown(
        """
        <div class="scene-3d-wrap">
            <div class="scene-3d-card">
                <div style="font-size:2.5rem; margin-bottom:10px;">🎞️👑</div>
                <div style="font-size:1.2rem; font-weight:800;">Slot Film Animasi 3D</div>
                <div style="font-size:0.9rem; opacity:0.92; max-width:460px; margin-top:8px;">
                    Upload video MP4 hasil render 3D kamu ke <b>assets/story_3d.mp4</b> di GitHub,
                    maka filmnya akan otomatis tampil di sini.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
st.markdown("</div>", unsafe_allow_html=True)

# 2. KISAH HIDUP PER BABAK
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.subheader("📖 Kisah Perjalanan")
for item in CONFIG["chapters"]:
    st.markdown(
        f"""
        <div class="story-step">
            <div style="font-size:0.78rem; font-weight:700; color:#ad1457; letter-spacing:0.06em;">
                {item["emoji"]} {item["bab"]}
            </div>
            <div style="font-size:1.18rem; font-weight:700; color:#1e293b; margin:2px 0 6px 0;">
                {item["judul"]}
            </div>
            <div style="font-size:0.96rem; color:#475569; line-height:1.65;">
                {item["cerita"]}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
st.markdown("</div>", unsafe_allow_html=True)

# 3. DETAIL ACARA & HITUNG MUNDUR
target_dt = datetime.fromisoformat(CONFIG["tanggal_acara"])
hari = max((target_dt - datetime.now()).days, 0)

st.markdown(
    f"""
    <div class="glass-card" style="text-align:center;">
        <div class="badge">SAVE THE DATE</div>
        <h3 style="margin:6px 0 10px 0; color:#1e293b;">{CONFIG["tanggal_teks"]}</h3>
        <p style="margin:4px 0; color:#475569;"><b>Waktu:</b> {CONFIG["waktu_teks"]}</p>
        <p style="margin:4px 0; color:#475569;"><b>Tempat:</b> {CONFIG["lokasi_nama"]} — {CONFIG["lokasi_alamat"]}</p>
        <div style="margin:18px auto 14px auto; display:inline-block; background:#fce4ec; color:#ad1457; padding:10px 22px; border-radius:14px; font-weight:800; font-size:1.1rem;">
            ⏳ {hari} Hari Menuju Hari Bahagia
        </div>
        <br>
        <a href="{CONFIG["maps_url"]}" target="_blank"
           style="display:inline-block; margin-top:8px; text-decoration:none; background:#1e293b; color:white; padding:10px 22px; border-radius:999px; font-weight:600; font-size:0.92rem;">
           📍 Buka Google Maps
        </a>
    </div>
    """,
    unsafe_allow_html=True,
)

# 4. RSVP & UCAPAN
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.subheader("💌 Ucapan & Doa")
with st.form("rsvp_form", clear_on_submit=True):
    nama_pengirim = st.text_input("Nama", value="" if guest_name == "Tamu Undangan" else guest_name)
    status_hadir = st.selectbox("Kehadiran", ["Hadir", "Masih Ragu", "Tidak Bisa Hadir"])
    pesan = st.text_area("Tulis doa untuk Indah & Fauzi")
    kirim = st.form_submit_button("Kirim Ucapan")

    if kirim:
        if nama_pengirim.strip() and pesan.strip():
            st.session_state.ucapan_list.insert(
                0,
                {
                    "nama": nama_pengirim.strip(),
                    "kehadiran": status_hadir,
                    "pesan": pesan.strip(),
                },
            )
            st.success("Ucapanmu sudah terkirim!")
        else:
            st.warning("Isi nama dan ucapan dulu ya.")

for u in st.session_state.ucapan_list:
    st.markdown(
        f"""
        <div style="background:#fff8fb; border-radius:14px; padding:12px 16px; margin-top:10px; border:1px solid #f8bbd0;">
            <b>{u["nama"]}</b>
            <span style="font-size:0.78rem; background:#fce4ec; color:#ad1457; padding:2px 8px; border-radius:999px; margin-left:6px;">
                {u["kehadiran"]}
            </span>
            <div style="color:#475569; margin-top:6px; font-size:0.94rem;">{u["pesan"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
st.markdown("</div>", unsafe_allow_html=True)
