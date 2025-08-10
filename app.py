import streamlit as st
import google.generativeai as genai
import os

# --- Sayfa Ayarları ---
st.set_page_config(
    page_title="Kişisel Analiz Asistanı",
    page_icon="⚽",
    layout="wide"
)

# --- Yapay Zeka Bağlantısı ---
# API Anahtarını Streamlit'in kendi "Secrets" bölümünden güvenli bir şekilde alacağız
try:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-1.5-pro-latest')
except Exception as e:
    st.error(f"API Anahtarı hatası! Lütfen Streamlit Cloud'daki 'Secrets' bölümünü kontrol edin. Hata: {e}")

# --- Web Sitesi Arayüzü ---
st.title("⚽ Kişisel Futbol Analiz Asistanı")
st.markdown("Aşağıdaki kutuya istediğiniz analizi, maçı veya soruyu yazabilirsiniz.")

# Kullanıcıdan gelen soruyu almak için bir metin alanı
user_query = st.text_area("Analiz isteğiniz:", height=150, placeholder="Örnek: Bu haftaki Premier Lig maçlarını analiz et ve tahminlerini belirt.")

# Analizi başlatacak buton
if st.button("Analiz Et", type="primary"):
    if user_query:
        # Butona basıldığında "çalışıyor" animasyonu göster
        with st.spinner("Analiz hazırlanıyor, lütfen bekleyin..."):
            try:
                # Gemini API'ye isteği gönder
                response = model.generate_content(user_query)
                # Gelen cevabı ekrana yazdır
                st.subheader("Analiz Sonucu:")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"Analiz sırasında bir hata oluştu: {e}")
    else:
        st.warning("Lütfen analiz için bir soru veya konu girin.")