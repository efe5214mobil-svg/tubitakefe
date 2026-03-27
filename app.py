import streamlit as st
from groq import Groq
import os

# Sayfa başlığı
st.set_page_config(page_title="MEB Yönetmelik Asistanı", page_icon="📚")
st.title("📚 MEB Ortaöğretim Yönetmelik Asistanı")

# API Anahtarını Streamlit Secrets üzerinden alıyoruz
GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
client = Groq(api_key=GROQ_API_KEY)

# NOT: vector_db tanımını burada yapman veya bir dosyadan yüklemen gerekir.
# Örn: vector_db = load_my_vector_db() 

def okul_asistani_sorgula(soru):
    # Vector DB aramasını burada gerçekleştiriyoruz
    docs = vector_db.similarity_search(soru, k=6)
    baglam = "\n\n".join([doc.page_content for doc in docs])

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": "Sen MEB Ortaöğretim Kurumları Yönetmeliği konusunda uzman bir asistansın. Sadece bağlamdaki bilgileri kullan."
            },
            {
                "role": "user",
                "content": f"Bağlam:\n{baglam}\n\nSoru: {soru}"
            }
        ],
        model="llama3-8b-8192", # Not: Kullandığın model ismini Groq paneline göre güncelle
        temperature=0,
    )
    return chat_completion.choices[0].message.content

# Kullanıcı Arayüzü
soru = st.text_input("Yönetmelikle ilgili sorunuzu yazın:", placeholder="Örn: Sınıf geçme şartları nelerdir?")

if soru:
    with st.spinner("Yönetmelik taranıyor..."):
        try:
            cevap = okul_asistani_sorgula(soru)
            st.markdown("### Cevap:")
            st.write(cevap)
        except Exception as e:
            st.error(f"Bir hata oluştu: {e}")
