import streamlit as st
import time
import random

st.set_page_config(
    page_title="Untuk Nurul 💖",
    page_icon="🌸",
    layout="centered"
)

# ===== SESSION STATE =====
if "step" not in st.session_state:
    st.session_state.step = 0
if "typed" not in st.session_state:
    st.session_state.typed = False

# ===== STYLE : KERTAS VINTAGE =====
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f3e5c7, #e6d3a3);
}
.center { text-align: center; }
.big { font-size: 120px; text-align: center; }
.text {
    font-size: 18px;
    white-space: pre-wrap;
    background: #f8ecd6;
    padding: 24px;
    border-radius: 12px;
    border: 2px solid #d6b98c;
    box-shadow: 4px 6px 12px rgba(0,0,0,0.15);
    font-family: "Comic Sans MS", "Segoe UI", cursive;
}
</style>
""", unsafe_allow_html=True)

# ===== STEP 0: PAGI + MATAHARI =====
if st.session_state.step == 0:
    sun = st.empty()
    for s in range(60, 160, 10):
        sun.markdown(f"<div class='center' style='font-size:{s}px'>🌞</div>", unsafe_allow_html=True)
        time.sleep(0.2)

    greet = st.empty()
    txt = ""
    for c in "Selamat pagii cintaku sayangku":
        txt += c
        greet.markdown(f"<div class='center'>{txt}</div>", unsafe_allow_html=True)
        time.sleep(0.07)

    time.sleep(1)
    st.session_state.step = 1
    st.rerun()

# ===== STEP 1: PERTANYAAN =====
elif st.session_state.step == 1:
    st.markdown("## 💭 Apakah kamu bahagia sama aku?")
    jawab = st.radio("", ["Iya 😊", "Tidak 😢"])

    if st.button("Jawab"):
        emo = st.empty()
        if "Tidak" in jawab:
            for e in ["😢", "💔", "😢"]:
                emo.markdown(f"<div class='big'>{e}</div>", unsafe_allow_html=True)
                time.sleep(0.6)
        else:
            for e in ["😊", "✨", "😊"]:
                emo.markdown(f"<div class='big'>{e}</div>", unsafe_allow_html=True)
                time.sleep(0.6)
            st.session_state.step = 2
            st.rerun()

# ===== STEP 2: KUE =====
elif st.session_state.step == 2:
    cake = st.empty()
    for s in range(60, 170, 12):
        cake.markdown(f"<div class='center' style='font-size:{s}px'>🎂</div>", unsafe_allow_html=True)
        time.sleep(0.25)
    st.session_state.step = 3
    st.rerun()

# ===== STEP 3: BALON =====
elif st.session_state.step == 3:
    st.balloons()
    time.sleep(2)
    st.session_state.step = 4
    st.rerun()

# ===== STEP 4: SURAT KELUAR + ISI =====
elif st.session_state.step == 4:
    anim = st.empty()
    for s in ["📬", "📬✉️", "✉️", "📄"]:
        anim.markdown(f"<div class='big'>{s}</div>", unsafe_allow_html=True)
        time.sleep(0.6)

    surat = (
        "Halooo Nurul sayang cintaku duniakuuu...\n\n"
        "Selamat ulang tahun yaa cantik, aku sayaang banget sama kamu, aku harap apa yang kamu ingin capai segera kamu dapatkan. "
        "Terimakasih banyak ya sayang udah nemenin aku kurang lebih setengah tahun ini, aku harap kamu bakal terus sama aku kedepannya "
        "dan aku jadi orang yg nemenin kamu disaat kamu susah, senang, dan dikondisi apapun. "
        "Semoga kita saling tumbuh dan berkembang menjadi lebih baik ya sayangku. Aku janji aku bakal usahakan yang terbaik buat kamu sayang. "
        "Semangaat terus kuliahnya ya meski cape dan banyak tugas, jadiin aku tempat kamu cerita yang nyaman ya sayang. "
        "Jangan takut-takut terus buat masa depan kamu ya sayang, bagi cerita dan masa depan kamu sama aku biar kita bangun masa depan "
        "yang lebih cerah dan sukses ya sayang, makasii buat semuanya ya sayaang, wish u all the best<3\n\n"
        "Salam hangat,\n"
        "Gilfan"
    )

    box = st.empty()
    if not st.session_state.typed:
        out = ""
        for i, c in enumerate(surat):
            out += c
            cursor = "▍" if i % 2 == 0 else ""
            box.markdown(f"<div class='text'>{out}{cursor}</div>", unsafe_allow_html=True)
            time.sleep(0.035)
        st.session_state.typed = True
    else:
        box.markdown(f"<div class='text'>{surat}</div>", unsafe_allow_html=True)

    if st.button("Lanjut 💕"):
        st.session_state.step = 5
        st.rerun()

# ===== STEP 5: PERASAAN =====
elif st.session_state.step == 5:
    st.radio("Perasaan kamu setelah baca?", ["😊 Senyum", "🥹 Terharu", "❤️ Disayang banget"])
    if st.button("Lanjut 🤍"):
        st.session_state.step = 6
        st.rerun()

# ===== STEP 6: AKHIR =====
else:
    area = st.empty()
    for _ in range(30):
        area.markdown(
            f"<div class='big'>{random.choice(['❤️','🌸','💖','🌷','💕','💐'])}</div>",
            unsafe_allow_html=True
        )
        time.sleep(0.4)

    st.markdown("<div class='center'>aku selalu di sini buat kamu 🤍</div>", unsafe_allow_html=True)
