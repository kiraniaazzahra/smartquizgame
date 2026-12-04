import random
from abc import ABC, abstractmethod

import streamlit as st


# =========================================================
# 1. ABSTRACTION: kelas abstrak untuk semua jenis pertanyaan
# =========================================================
class Question(ABC):
    def __init__(self, question_text, category, difficulty, points=10):
        self.__question_text = question_text       # ENCAPSULATION
        self.__category = category
        self.__difficulty = difficulty
        self.__points = points

    @property
    def question_text(self):
        return self.__question_text

    @property
    def category(self):
        return self.__category

    @property
    def difficulty(self):
        return self.__difficulty

    @property
    def points(self):
        return self.__points

    @abstractmethod
    def get_options(self):
        """Setiap jenis pertanyaan wajib menyediakan pilihan jawaban."""
        pass

    @abstractmethod
    def check_answer(self, answer):
        """Setiap jenis pertanyaan wajib memiliki cara memeriksa jawaban."""
        pass

    @property
    @abstractmethod
    def answer_text(self):
        """Mengembalikan jawaban benar dalam bentuk teks."""
        pass


# =========================================================
# 2. INHERITANCE + POLYMORPHISM: jenis pertanyaan berbeda
# =========================================================
class MultipleChoiceQuestion(Question):
    def __init__(self, question_text, options, correct_answer,
                 category, difficulty, points=10, explanation=""):
        super().__init__(question_text, category, difficulty, points)
        self.__options = options
        self.__correct_answer = correct_answer
        self.explanation = explanation

    def get_options(self):
        return self.__options

    def check_answer(self, answer):
        return answer == self.__correct_answer

    @property
    def answer_text(self):
        return self.__correct_answer


class TrueFalseQuestion(Question):
    def __init__(self, question_text, correct_answer,
                 category, difficulty, points=10, explanation=""):
        super().__init__(question_text, category, difficulty, points)
        self.__correct_answer = correct_answer
        self.explanation = explanation

    def get_options(self):
        return ["Benar", "Salah"]

    def check_answer(self, answer):
        return answer == self.__correct_answer

    @property
    def answer_text(self):
        return self.__correct_answer


# =========================================================
# 3. CLASS GAME: mengelola alur permainan dan skor
# =========================================================
class QuizGame:
    def __init__(self, player_name, questions):
        self.__player_name = player_name
        self.__questions = questions
        self.__current_index = 0
        self.__score = 0
        self.__correct_count = 0
        self.__wrong_count = 0
        self.__answered = False
        self.__selected_answer = None
        self.__answer_history = []
        self.__finished = False

    @property
    def player_name(self):
        return self.__player_name

    @property
    def questions(self):
        return self.__questions

    @property
    def current_index(self):
        return self.__current_index

    @property
    def current_question(self):
        if self.__questions and self.__current_index < len(self.__questions):
            return self.__questions[self.__current_index]
        return None

    @property
    def score(self):
        return self.__score

    @property
    def correct_count(self):
        return self.__correct_count

    @property
    def wrong_count(self):
        return self.__wrong_count

    @property
    def answered(self):
        return self.__answered

    @property
    def selected_answer(self):
        return self.__selected_answer

    @property
    def answer_history(self):
        return self.__answer_history

    @property
    def finished(self):
        return self.__finished

    @property
    def total_questions(self):
        return len(self.__questions)

    def submit_answer(self, answer):
        if self.__answered or self.__finished:
            return None

        question = self.current_question
        self.__selected_answer = answer
        self.__answered = True
        is_correct = question.check_answer(answer)

        if is_correct:
            self.__score += question.points
            self.__correct_count += 1
        else:
            self.__wrong_count += 1

        self.__answer_history.append({
            "question": question.question_text,
            "your_answer": answer,
            "correct_answer": question.answer_text,
            "is_correct": is_correct,
            "points": question.points if is_correct else 0,
            "explanation": question.explanation,
        })
        return is_correct

    def next_question(self):
        if self.__current_index < self.total_questions - 1:
            self.__current_index += 1
            self.__answered = False
            self.__selected_answer = None
        else:
            self.__finished = True

    def finish_game(self):
        self.__finished = True

    def accuracy(self):
        if self.total_questions == 0:
            return 0
        return round((self.__correct_count / self.total_questions) * 100)


# =========================================================
# 4. DATA PERTANYAAN
# =========================================================
def create_question_bank():
    return [
        MultipleChoiceQuestion(
            "Apa kepanjangan dari CPU?",
            ["Central Processing Unit", "Computer Personal Unit",
             "Central Program Utility", "Control Processing User"],
            "Central Processing Unit", "Teknologi", "Mudah", 10,
            "CPU merupakan komponen utama yang memproses instruksi pada komputer."
        ),
        TrueFalseQuestion(
            "Python termasuk bahasa pemrograman tingkat tinggi.",
            "Benar", "Pemrograman", "Mudah", 10,
            "Python dikenal sebagai bahasa pemrograman tingkat tinggi."
        ),
        MultipleChoiceQuestion(
            "Manakah yang termasuk perangkat input komputer?",
            ["Monitor", "Keyboard", "Speaker", "Printer"],
            "Keyboard", "Komputer", "Mudah", 10,
            "Keyboard digunakan untuk memasukkan data atau perintah."
        ),
        MultipleChoiceQuestion(
            "Apa fungsi utama HTML dalam pengembangan web?",
            ["Mengatur struktur halaman", "Mengelola database",
             "Mengamankan jaringan", "Mengolah gambar"],
            "Mengatur struktur halaman", "Pemrograman", "Sedang", 15,
            "HTML digunakan untuk membangun struktur konten halaman web."
        ),
        TrueFalseQuestion(
            "RAM menyimpan data secara permanen meskipun komputer dimatikan.",
            "Salah", "Komputer", "Sedang", 15,
            "RAM bersifat volatile, sehingga data di dalamnya hilang saat daya mati."
        ),
        MultipleChoiceQuestion(
            "Manakah contoh sistem manajemen basis data (DBMS)?",
            ["MySQL", "Google Chrome", "Canva", "Visual Studio Code"],
            "MySQL", "Basis Data", "Sedang", 15,
            "MySQL adalah DBMS relasional yang digunakan untuk mengelola database."
        ),
        MultipleChoiceQuestion(
            "Apa kepanjangan dari IP pada jaringan komputer?",
            ["Internet Protocol", "Internal Program",
             "Interface Process", "Input Port"],
            "Internet Protocol", "Jaringan", "Sedang", 15,
            "IP adalah singkatan dari Internet Protocol."
        ),
        TrueFalseQuestion(
            "Dalam OOP, encapsulation membantu melindungi data di dalam class.",
            "Benar", "Pemrograman", "Sulit", 20,
            "Encapsulation membatasi akses langsung ke atribut dan menyediakan akses melalui method atau property."
        ),
        MultipleChoiceQuestion(
            "Struktur data Python yang menyimpan pasangan key dan value adalah ...",
            ["List", "Tuple", "Dictionary", "Set"],
            "Dictionary", "Pemrograman", "Sulit", 20,
            "Dictionary menyimpan data dalam bentuk pasangan key dan value."
        ),
        MultipleChoiceQuestion(
            "Apa tujuan utama penggunaan Git?",
            ["Mengedit video", "Mengelola versi kode",
             "Membuat desain UI", "Menghapus virus"],
            "Mengelola versi kode", "Teknologi", "Sulit", 20,
            "Git merupakan version control system untuk melacak perubahan kode."
        ),

        # Tambahan pertanyaan: Teknologi
        MultipleChoiceQuestion(
            "Apa kepanjangan dari URL?",
            ["Uniform Resource Locator", "Universal Reference Link",
             "User Resource Location", "Unified Routing Language"],
            "Uniform Resource Locator", "Teknologi", "Mudah", 10,
            "URL adalah alamat yang digunakan untuk mengakses sumber daya di internet."
        ),
        TrueFalseQuestion(
            "Cloud computing memungkinkan pengguna mengakses layanan komputasi melalui internet.",
            "Benar", "Teknologi", "Mudah", 10,
            "Cloud computing menyediakan sumber daya komputasi melalui jaringan internet."
        ),
        MultipleChoiceQuestion(
            "Manakah contoh sistem operasi untuk perangkat komputer?",
            ["Windows", "MySQL", "HTML", "Figma"],
            "Windows", "Teknologi", "Mudah", 10,
            "Windows merupakan salah satu sistem operasi komputer."
        ),
        TrueFalseQuestion(
            "Bluetooth merupakan teknologi komunikasi nirkabel jarak dekat.",
            "Benar", "Teknologi", "Sedang", 15,
            "Bluetooth digunakan untuk pertukaran data dalam jarak relatif dekat."
        ),
        MultipleChoiceQuestion(
            "Teknologi yang digunakan untuk menghubungkan berbagai perangkat fisik ke internet disebut ...",
            ["Internet of Things", "Virtual Reality", "Compiler", "Spreadsheet"],
            "Internet of Things", "Teknologi", "Sedang", 15,
            "Internet of Things (IoT) menghubungkan perangkat fisik agar dapat bertukar data."
        ),
        TrueFalseQuestion(
            "Artificial Intelligence dapat digunakan untuk mengenali pola dari data.",
            "Benar", "Teknologi", "Sulit", 20,
            "AI dapat mempelajari pola dari data untuk melakukan tugas tertentu."
        ),

        # Tambahan pertanyaan: Komputer
        MultipleChoiceQuestion(
            "Komponen komputer yang bertugas menampilkan output visual adalah ...",
            ["Monitor", "Mouse", "Microphone", "Scanner"],
            "Monitor", "Komputer", "Mudah", 10,
            "Monitor menampilkan informasi dalam bentuk visual."
        ),
        TrueFalseQuestion(
            "Mouse termasuk perangkat output.",
            "Salah", "Komputer", "Mudah", 10,
            "Mouse adalah perangkat input untuk menggerakkan pointer dan memilih objek."
        ),
        MultipleChoiceQuestion(
            "Komponen yang menjadi tempat menghubungkan berbagai perangkat keras komputer adalah ...",
            ["Motherboard", "Flashdisk", "Heatsink", "Casing"],
            "Motherboard", "Komputer", "Sedang", 15,
            "Motherboard menjadi papan utama tempat komponen komputer terhubung."
        ),
        MultipleChoiceQuestion(
            "Apa fungsi utama power supply pada komputer?",
            ["Menyuplai daya listrik", "Menyimpan file",
             "Memproses instruksi", "Menampilkan gambar"],
            "Menyuplai daya listrik", "Komputer", "Sedang", 15,
            "Power supply mengubah dan menyalurkan daya listrik ke komponen komputer."
        ),
        TrueFalseQuestion(
            "SSD umumnya memiliki kecepatan akses data lebih tinggi daripada HDD.",
            "Benar", "Komputer", "Sulit", 20,
            "SSD menggunakan memori flash dan umumnya memiliki waktu akses lebih cepat."
        ),
        MultipleChoiceQuestion(
            "Satuan yang umum digunakan untuk mengukur kapasitas RAM adalah ...",
            ["GB", "GHz", "DPI", "Volt"],
            "GB", "Komputer", "Sulit", 20,
            "Kapasitas RAM umumnya dinyatakan dalam gigabyte (GB)."
        ),

        # Tambahan pertanyaan: Pemrograman
        MultipleChoiceQuestion(
            "Simbol untuk komentar satu baris pada Python adalah ...",
            ["#", "//", "/*", "--"],
            "#", "Pemrograman", "Mudah", 10,
            "Python menggunakan tanda pagar (#) untuk komentar satu baris."
        ),
        TrueFalseQuestion(
            "Variabel digunakan untuk menyimpan suatu nilai dalam program.",
            "Benar", "Pemrograman", "Mudah", 10,
            "Variabel merupakan nama yang merujuk pada nilai atau objek."
        ),
        MultipleChoiceQuestion(
            "Tipe data Python untuk menyimpan nilai True atau False adalah ...",
            ["bool", "str", "int", "float"],
            "bool", "Pemrograman", "Mudah", 10,
            "Tipe data bool memiliki dua nilai, yaitu True dan False."
        ),
        MultipleChoiceQuestion(
            "Perintah Python untuk menampilkan teks ke layar adalah ...",
            ["print()", "input()", "type()", "len()"],
            "print()", "Pemrograman", "Sedang", 15,
            "Fungsi print() digunakan untuk menampilkan output."
        ),
        TrueFalseQuestion(
            "List pada Python dapat menyimpan lebih dari satu elemen.",
            "Benar", "Pemrograman", "Sedang", 15,
            "List adalah struktur data yang dapat menyimpan kumpulan elemen."
        ),
        MultipleChoiceQuestion(
            "Perulangan yang digunakan untuk mengiterasi elemen dalam sebuah koleksi adalah ...",
            ["for", "if", "def", "class"],
            "for", "Pemrograman", "Sedang", 15,
            "Perulangan for dapat digunakan untuk mengakses elemen koleksi satu per satu."
        ),
        MultipleChoiceQuestion(
            "Kata kunci untuk membuat sebuah class pada Python adalah ...",
            ["class", "object", "define", "struct"],
            "class", "Pemrograman", "Sulit", 20,
            "Python menggunakan kata kunci class untuk mendefinisikan class."
        ),
        TrueFalseQuestion(
            "Method __init__ biasanya dijalankan ketika objek dibuat.",
            "Benar", "Pemrograman", "Sulit", 20,
            "__init__ merupakan initializer yang dipanggil saat instance dibuat."
        ),

        # Tambahan pertanyaan: Basis Data
        MultipleChoiceQuestion(
            "Kepanjangan DBMS adalah ...",
            ["Database Management System", "Data Backup Management Service",
             "Digital Base Memory System", "Database Main Server"],
            "Database Management System", "Basis Data", "Mudah", 10,
            "DBMS adalah perangkat lunak untuk membuat dan mengelola basis data."
        ),
        TrueFalseQuestion(
            "Primary key digunakan untuk mengidentifikasi setiap record secara unik.",
            "Benar", "Basis Data", "Mudah", 10,
            "Primary key memiliki nilai unik untuk membedakan setiap record."
        ),
        MultipleChoiceQuestion(
            "Perintah SQL untuk mengambil data dari tabel adalah ...",
            ["SELECT", "INSERT", "UPDATE", "DELETE"],
            "SELECT", "Basis Data", "Sedang", 15,
            "SELECT digunakan untuk mengambil atau menampilkan data."
        ),
        MultipleChoiceQuestion(
            "Perintah SQL untuk menambahkan data baru ke tabel adalah ...",
            ["INSERT INTO", "ALTER TABLE", "DROP TABLE", "SELECT"],
            "INSERT INTO", "Basis Data", "Sedang", 15,
            "INSERT INTO digunakan untuk menambahkan record baru."
        ),
        TrueFalseQuestion(
            "Foreign key dapat digunakan untuk menghubungkan dua tabel.",
            "Benar", "Basis Data", "Sedang", 15,
            "Foreign key merujuk pada key di tabel lain untuk membentuk relasi."
        ),
        MultipleChoiceQuestion(
            "Normalisasi database bertujuan untuk ...",
            ["Mengurangi redundansi data", "Memperbesar ukuran tabel",
             "Menghapus seluruh relasi", "Menggandakan record"],
            "Mengurangi redundansi data", "Basis Data", "Sulit", 20,
            "Normalisasi membantu mengurangi duplikasi dan menjaga konsistensi data."
        ),
        TrueFalseQuestion(
            "Perintah DROP TABLE dapat menghapus struktur tabel dari database.",
            "Benar", "Basis Data", "Sulit", 20,
            "DROP TABLE menghapus tabel beserta data yang tersimpan di dalamnya."
        ),

        # Tambahan pertanyaan: Jaringan
        MultipleChoiceQuestion(
            "Perangkat yang menghubungkan beberapa jaringan dan meneruskan paket data adalah ...",
            ["Router", "Keyboard", "Scanner", "Projector"],
            "Router", "Jaringan", "Mudah", 10,
            "Router meneruskan paket data antarjaringan."
        ),
        TrueFalseQuestion(
            "LAN biasanya digunakan untuk menghubungkan perangkat dalam area terbatas.",
            "Benar", "Jaringan", "Mudah", 10,
            "LAN mencakup area lokal seperti rumah, laboratorium, atau gedung."
        ),
        MultipleChoiceQuestion(
            "Kepanjangan dari Wi-Fi yang umum dikenal adalah ...",
            ["Wireless Fidelity", "Wired File", "Wide Finder", "Wireless Filter"],
            "Wireless Fidelity", "Jaringan", "Sedang", 15,
            "Wi-Fi merupakan teknologi jaringan nirkabel untuk menghubungkan perangkat."
        ),
        MultipleChoiceQuestion(
            "Perangkat yang berfungsi menghubungkan banyak perangkat dalam satu jaringan LAN adalah ...",
            ["Switch", "Modem", "Webcam", "Plotter"],
            "Switch", "Jaringan", "Sedang", 15,
            "Switch menghubungkan perangkat dalam jaringan lokal dan meneruskan frame ke port tujuan."
        ),
        TrueFalseQuestion(
            "DNS membantu menerjemahkan nama domain menjadi alamat IP.",
            "Benar", "Jaringan", "Sulit", 20,
            "DNS menerjemahkan nama domain agar dapat ditemukan menggunakan alamat IP."
        ),
        MultipleChoiceQuestion(
            "Protokol yang umum digunakan untuk mengakses halaman web secara aman adalah ...",
            ["HTTPS", "FTP", "SMTP", "Telnet"],
            "HTTPS", "Jaringan", "Sulit", 20,
            "HTTPS menggunakan enkripsi TLS untuk melindungi komunikasi web."
        ),
    ]


def build_quiz(category, difficulty, total):
    bank = create_question_bank()
    filtered = [
        q for q in bank
        if (category == "Semua Kategori" or q.category == category)
        and (difficulty == "Semua Tingkat" or q.difficulty == difficulty)
    ]
    random.shuffle(filtered)
    return filtered[:min(total, len(filtered))]


# =========================================================
# 5. KONFIGURASI DAN TAMPILAN STREAMLIT
# =========================================================
st.set_page_config(
    page_title="QuizNova | Smart Quiz Game",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }
    .stApp {
        background:
          radial-gradient(circle at 10% 0%, rgba(91, 92, 246, .13), transparent 27%),
          radial-gradient(circle at 95% 12%, rgba(0, 196, 167, .10), transparent 24%),
          #0b1020;
        color: #f4f6ff;
    }
    [data-testid="stSidebar"] {
        background: #11182b;
        border-right: 1px solid rgba(255,255,255,.08);
    }
    h1, h2, h3 { font-family: 'Space Grotesk', sans-serif !important; }
    .hero {
        padding: 30px 32px;
        border: 1px solid rgba(255,255,255,.12);
        border-radius: 24px;
        background: linear-gradient(120deg, rgba(88,91,242,.28), rgba(0,190,170,.12));
        margin-bottom: 22px;
    }
    .hero-kicker {
        color: #aeb7ff; font-size: 12px; font-weight: 800;
        letter-spacing: 2px; text-transform: uppercase;
    }
    .hero-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: clamp(32px, 4vw, 48px); font-weight: 700;
        line-height: 1.08; margin: 10px 0;
    }
    .muted { color: #aab3ca; }
    .metric-card {
        background: rgba(255,255,255,.055);
        border: 1px solid rgba(255,255,255,.09);
        border-radius: 18px; padding: 19px 20px; min-height: 112px;
    }
    .metric-label { color: #aab3ca; font-size: 13px; }
    .metric-value {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 29px; font-weight: 700; margin-top: 7px;
    }
    .section-card {
        background: rgba(255,255,255,.045);
        border: 1px solid rgba(255,255,255,.09);
        border-radius: 20px; padding: 23px;
    }
    .question-card {
        background: linear-gradient(145deg, rgba(91,92,246,.17), rgba(255,255,255,.045));
        border: 1px solid rgba(142,145,255,.25);
        border-radius: 22px; padding: 26px; margin: 12px 0 18px;
    }
    .pill {
        display: inline-block; padding: 6px 11px; border-radius: 99px;
        background: rgba(117,122,255,.17); color: #c9cbff;
        font-size: 12px; font-weight: 700; margin-right: 6px;
    }
    div.stButton > button {
        border-radius: 12px; border: 1px solid rgba(255,255,255,.12);
        font-weight: 700; min-height: 44px;
    }
    div.stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #6865f5, #4c9cf4);
        border: none; color: white;
    }
    div[data-testid="stProgressBar"] > div > div {
        background: linear-gradient(90deg, #706bff, #28c9b0);
    }
    .result-score {
        font-family: 'Space Grotesk', sans-serif; font-size: 56px;
        font-weight: 800; color: #a8a5ff; text-align: center;
    }
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)


# Inisialisasi data sesi
if "page" not in st.session_state:
    st.session_state.page = "Dashboard"
if "game" not in st.session_state:
    st.session_state.game = None
if "player_name" not in st.session_state:
    st.session_state.player_name = "Player"
if "best_score" not in st.session_state:
    st.session_state.best_score = 0
if "games_played" not in st.session_state:
    st.session_state.games_played = 0
if "last_result" not in st.session_state:
    st.session_state.last_result = None


# Sidebar navigasi
with st.sidebar:
    st.markdown("## 🧠 QuizNova")
    st.caption("SMART QUIZ GAME")
    st.divider()
    st.markdown("**MENU UTAMA**")
    if st.button("🏠  Dashboard", use_container_width=True):
        st.session_state.page = "Dashboard"
        st.rerun()
    if st.button("🎮  Mulai Quiz", use_container_width=True):
        st.session_state.page = "Mulai Quiz"
        st.rerun()
    if st.button("🏆  Hasil & Statistik", use_container_width=True):
        st.session_state.page = "Hasil"
        st.rerun()
    if st.button("ℹ️  Tentang Aplikasi", use_container_width=True):
        st.session_state.page = "Tentang"
        st.rerun()
    st.divider()
    st.markdown("**PLAYER PROFILE**")
    st.markdown(f"👤 **{st.session_state.player_name}**")
    st.caption("Keep learning, keep leveling up!")
    st.markdown("---")
    st.caption("QuizNova • OOP Python + Streamlit")


# =========================================================
# HALAMAN DASHBOARD
# =========================================================
if st.session_state.page == "Dashboard":
    st.markdown(f"""
    <div class="hero">
        <div class="hero-kicker">WELCOME TO QUIZNOVA</div>
        <div class="hero-title">Asah pengetahuanmu.<br>Naikkan levelmu. ✨</div>
        <div class="muted">Platform smart quiz interaktif untuk menguji pengetahuan
        seputar teknologi, komputer, pemrograman, dan basis data.</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f'<div class="metric-card"><div class="metric-label">🎮 Quiz dimainkan</div><div class="metric-value">{st.session_state.games_played}</div></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="metric-card"><div class="metric-label">🏆 Skor terbaik</div><div class="metric-value">{st.session_state.best_score}</div></div>', unsafe_allow_html=True)
    with col3:
        last = st.session_state.last_result
        accuracy = f"{last['accuracy']}%" if last else "—"
        st.markdown(f'<div class="metric-card"><div class="metric-label">🎯 Akurasi terakhir</div><div class="metric-value">{accuracy}</div></div>', unsafe_allow_html=True)

    st.write("")
    left, right = st.columns([1.25, 1])
    with left:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.subheader("🚀 Siap menerima tantangan?")
        st.markdown("Pilih kategori, tentukan tingkat kesulitan, lalu jawab pertanyaan untuk mendapatkan poin.")
        st.markdown("""
        - 🧩 Pertanyaan pilihan ganda dan benar/salah
        - ⚡ Tingkat kesulitan mudah, sedang, dan sulit
        - 📊 Skor dan akurasi dihitung otomatis
        - 💡 Pembahasan jawaban setelah menjawab
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.subheader("📌 Cara bermain")
        st.markdown("""
        **01** — Masukkan nama pemain.

        **02** — Pilih kategori dan jumlah soal.

        **03** — Jawab setiap pertanyaan.

        **04** — Kumpulkan poin dan lihat hasilmu.
        """)
        st.markdown('</div>', unsafe_allow_html=True)

    st.write("")
    if st.button("🎮  MULAI PETUALANGAN QUIZ", type="primary", use_container_width=True):
        st.session_state.page = "Mulai Quiz"
        st.rerun()


# =========================================================
# HALAMAN MULAI QUIZ
# =========================================================
elif st.session_state.page == "Mulai Quiz":
    st.markdown("## 🎮 Mulai Smart Quiz")
    st.markdown('<p class="muted">Atur permainanmu sebelum memulai tantangan.</p>', unsafe_allow_html=True)

    with st.container(border=True):
        player = st.text_input("Nama pemain", value=st.session_state.player_name, max_chars=20)
        category = st.selectbox(
            "Pilih kategori",
            ["Semua Kategori", "Teknologi", "Komputer", "Pemrograman", "Basis Data", "Jaringan"]
        )
        difficulty = st.selectbox(
            "Tingkat kesulitan",
            ["Semua Tingkat", "Mudah", "Sedang", "Sulit"]
        )
        total = st.slider("Jumlah pertanyaan", min_value=3, max_value=40, value=10)

        available = build_quiz(category, difficulty, 40)
        st.caption(f"📚 Tersedia {len(available)} pertanyaan untuk kombinasi pilihan ini.")

        if st.button("🚀 Mulai Sekarang", type="primary", use_container_width=True):
            questions = build_quiz(category, difficulty, total)
            if not player.strip():
                st.warning("Nama pemain tidak boleh kosong.")
            elif not questions:
                st.error("Belum ada pertanyaan untuk filter tersebut. Coba kategori atau tingkat kesulitan lain.")
            else:
                st.session_state.player_name = player.strip()
                st.session_state.game = QuizGame(player.strip(), questions)
                st.session_state.page = "Permainan"
                st.rerun()


# =========================================================
# HALAMAN PERMAINAN
# =========================================================
elif st.session_state.page == "Permainan":
    game = st.session_state.game

    if game is None:
        st.warning("Belum ada permainan aktif. Mulai quiz terlebih dahulu.")
        if st.button("Kembali ke Mulai Quiz"):
            st.session_state.page = "Mulai Quiz"
            st.rerun()
    elif game.finished:
        st.session_state.page = "Hasil"
        st.rerun()
    else:
        question = game.current_question
        progress = (game.current_index + (1 if game.answered else 0)) / game.total_questions

        top1, top2, top3 = st.columns(3)
        top1.metric("Pertanyaan", f"{game.current_index + 1}/{game.total_questions}")
        top2.metric("Skor sementara", game.score)
        top3.metric("Jawaban benar", game.correct_count)

        st.progress(progress)
        st.markdown(f"""
        <div class="question-card">
            <span class="pill">{question.category}</span>
            <span class="pill">{question.difficulty}</span>
            <span class="pill">+{question.points} poin</span>
            <h3 style="margin-top:18px;">{question.question_text}</h3>
        </div>
        """, unsafe_allow_html=True)

        # POLYMORPHISM: pemanggilan get_options() bekerja sesuai objek pertanyaan.
        options = question.get_options()

        if not game.answered:
            selected = st.radio(
                "Pilih jawabanmu:",
                options,
                index=None,
                key=f"answer_{game.current_index}",
            )
            if st.button("Kunci Jawaban", type="primary", use_container_width=True):
                if selected is None:
                    st.warning("Pilih salah satu jawaban terlebih dahulu.")
                else:
                    game.submit_answer(selected)
                    st.rerun()
        else:
            if game.answer_history[-1]["is_correct"]:
                st.success(f"🎉 Benar! Kamu mendapatkan {question.points} poin.")
            else:
                st.error(f"Belum tepat. Jawaban yang benar: **{question.answer_text}**")

            if question.explanation:
                st.info(f"💡 **Pembahasan:** {question.explanation}")

            button_label = "Lihat Hasil Akhir 🏆" if game.current_index == game.total_questions - 1 else "Pertanyaan Berikutnya ➜"
            if st.button(button_label, type="primary", use_container_width=True):
                game.next_question()
                st.rerun()

        st.caption("Tips: baca pertanyaan dengan teliti sebelum mengunci jawaban.")


# =========================================================
# HALAMAN HASIL DAN STATISTIK
# =========================================================
elif st.session_state.page == "Hasil":
    game = st.session_state.game

    if game is None or not game.finished:
        last = st.session_state.last_result
        st.markdown("## 🏆 Hasil & Statistik")
        if last:
            st.info(f"Hasil permainan terakhir — **{last['player']}**, skor **{last['score']}**, akurasi **{last['accuracy']}%**.")
        else:
            st.info("Belum ada hasil permainan. Selesaikan satu quiz untuk melihat statistik.")
        if st.button("Mulai Quiz", type="primary"):
            st.session_state.page = "Mulai Quiz"
            st.rerun()
    else:
        accuracy = game.accuracy()
        st.markdown("## 🏆 Quiz Selesai!")
        st.markdown(f"<div class='result-score'>{game.score}</div>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center;color:#aab3ca;'>TOTAL POINTS</p>", unsafe_allow_html=True)

        if accuracy >= 80:
            st.success("🌟 Luar biasa! Pemahamanmu sangat baik.")
        elif accuracy >= 60:
            st.info("👏 Bagus! Terus berlatih untuk mendapatkan skor lebih tinggi.")
        else:
            st.warning("💪 Jangan menyerah. Coba lagi dan tingkatkan skormu!")

        a, b, c = st.columns(3)
        a.metric("Akurasi", f"{accuracy}%")
        b.metric("Jawaban benar", game.correct_count)
        c.metric("Jawaban salah", game.wrong_count)

        st.markdown("### 📝 Review jawaban")
        for i, item in enumerate(game.answer_history, start=1):
            icon = "✅" if item["is_correct"] else "❌"
            with st.expander(f"{icon} Pertanyaan {i}: {item['question']}"):
                st.write(f"Jawaban kamu: **{item['your_answer']}**")
                st.write(f"Jawaban benar: **{item['correct_answer']}**")
                st.write(f"Perolehan poin: **{item['points']}**")
                if item["explanation"]:
                    st.caption(item["explanation"])

        if st.button("🔄 Main Lagi", type="primary", use_container_width=True):
            st.session_state.games_played += 1
            st.session_state.best_score = max(st.session_state.best_score, game.score)
            st.session_state.last_result = {
                "player": game.player_name,
                "score": game.score,
                "accuracy": accuracy,
            }
            st.session_state.game = None
            st.session_state.page = "Mulai Quiz"
            st.rerun()

        if st.button("🏠 Kembali ke Dashboard", use_container_width=True):
            st.session_state.games_played += 1
            st.session_state.best_score = max(st.session_state.best_score, game.score)
            st.session_state.last_result = {
                "player": game.player_name,
                "score": game.score,
                "accuracy": accuracy,
            }
            st.session_state.game = None
            st.session_state.page = "Dashboard"
            st.rerun()


# =========================================================
# HALAMAN TENTANG
# =========================================================
elif st.session_state.page == "Tentang":
    st.markdown("## ℹ️ Tentang QuizNova")
    st.markdown("""
    <div class="section-card">
        <h3>Smart Quiz Game</h3>
        <p class="muted">QuizNova adalah aplikasi kuis interaktif berbasis Python Streamlit
        yang menerapkan konsep Object-Oriented Programming (OOP).</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    st.markdown("### Konsep OOP yang diterapkan")
    concepts = [
        ("Class", "Question, MultipleChoiceQuestion, TrueFalseQuestion, dan QuizGame menjadi cetak biru objek."),
        ("Method", "get_options(), check_answer(), submit_answer(), next_question(), dan accuracy() menjalankan perilaku objek."),
        ("Encapsulation", "Atribut penting disimpan sebagai atribut private dengan awalan __ dan diakses melalui property atau method."),
        ("Inheritance", "MultipleChoiceQuestion dan TrueFalseQuestion mewarisi class abstrak Question."),
        ("Polymorphism", "Method get_options() dan check_answer() memiliki implementasi berbeda pada setiap jenis pertanyaan."),
        ("Abstraction", "Question menggunakan ABC dan abstractmethod sehingga subclass wajib mengimplementasikan method tertentu."),
    ]
    for title, description in concepts:
        with st.expander(f"**{title}**"):
            st.write(description)

    st.caption("Dibuat menggunakan Python, Streamlit, dan prinsip Object-Oriented Programming.")
