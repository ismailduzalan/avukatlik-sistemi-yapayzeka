
import streamlit as st
import json
import torch
from sentence_transformers import SentenceTransformer, util
from base64 import b64encode

# === GÖRSEL STİL ===
def arka_plan_ayarla(image_path):
    try:
        with open(image_path, "rb") as image_file:
            encoded = b64encode(image_file.read()).decode()
        st.markdown(f'''
            <style>
            .stApp {{
                background-image: url("data:image/jpg;base64,{encoded}");
                background-size: cover;
                background-attachment: fixed;
                background-position: center;
            }}
            </style>
        ''', unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning("Arkaplan görseli bulunamadı. 'arkaplan.jpg' dosyası klasörde olmalı.")

def soru_karti(soru):
    st.markdown(f'''
        <div style="background-color:#e3f2fd; padding:15px; border-radius:10px; margin-bottom:10px;">
            <strong>Kullanıcı:</strong><br>{soru}
        </div>
    ''', unsafe_allow_html=True)

def cevap_karti(cevap):
    st.markdown(f'''
        <div style="background-color:#f1f8e9; padding:15px; border-radius:10px;">
            <strong>Bot:</strong><br>{cevap}
        </div>
    ''', unsafe_allow_html=True)

# === BAŞLIK ===
st.markdown('''
    <style>
    .main-title {
        font-size: 36px;
        text-align: center;
        font-weight: bold;
        color: #2c3e50;
        margin-bottom: 30px;
    }
    </style>
    <div class="main-title">⚖️ Yapay Zekâ Hakim – Anayasa Chatbot</div>
''', unsafe_allow_html=True)

# === ARKA PLAN AYARLA (opsiyonel) ===
arka_plan_ayarla("arkaplan.jpg")

# === VERİYİ YÜKLE ===
@st.cache_data
def veri_yukle():
    with open("veri/train.json", "r", encoding="utf-8") as f:
        return json.load(f)

# === MODELİ VE EMBEDDING'LERİ HAZIRLA ===
@st.cache_resource
def model_ve_embedding_hazirla(data):
    model = SentenceTransformer("paraphrase-MiniLM-L6-v2")
    sorular = [item["Soru"] for item in data]
    cevaplar = [item["Cevap"] for item in data]
    embeddings = model.encode(sorular, convert_to_tensor=True)
    return model, embeddings, cevaplar

# === CEVAP BULMA ===
def cevap_bul_semantik(soru, model, embeddings, cevaplar):
    soru_embedding = model.encode(soru, convert_to_tensor=True)
    benzerlikler = util.pytorch_cos_sim(soru_embedding, embeddings)[0]
    en_yakin_indeks = torch.argmax(benzerlikler).item()
    skor = benzerlikler[en_yakin_indeks].item()
    if skor > 0.5:
        return cevaplar[en_yakin_indeks]
    else:
        return "Bu soruya dair anlamlı bir eşleşme bulamadım."

# === UYGULAMA AKIŞI ===
data = veri_yukle()
model, embeddings, cevaplar = model_ve_embedding_hazirla(data)

soru = st.text_input("❓ Anayasaya dair bir soru sorun:")
if st.button("Sor") and soru.strip():
    cevap = cevap_bul_semantik(soru, model, embeddings, cevaplar)
    soru_karti(soru)
    cevap_karti(cevap)
