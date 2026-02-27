import streamlit as st

# Sayfa Ayarları
st.set_page_config(page_title="Emir Web Hesap", page_icon="🚀")

st.title("🚀 EMİR KOMUTA MERKEZİ: WEB")
st.write("Bu uygulama artık tüm dünyada yayında!")

# Girişler
sayi1 = st.number_input("Birinci Sayı", value=0)
sayi2 = st.number_input("İkinci Sayı", value=0)

islem = st.selectbox("İşlem Seç", ["Topla", "Çıkar", "Çarp", "Böl"])

if st.button("HESAPLA"):
    if islem == "Topla":
        sonuc = sayi1 + sayi2
    elif islem == "Çıkar":
        sonuc = sayi1 - sayi2
    elif islem == "Çarp":
        sonuc = sayi1 * sayi2
    elif islem == "Böl":
        sonuc = sayi1 / sayi2 if sayi2 != 0 else "Hata!"
    
    st.success(f"Sonuç: {sonuc}")
    st.balloons() # Balonlar gelsin!
