import streamlit as st

# Sayfa yapılandırması
st.set_page_config(
    page_title="Çal MYO Gıda Teknolojisi Not Ortalama Hesaplayıcısı",
    page_icon="🎓",
    layout="centered"
)

# Başlık ve Açıklama
st.title("🎓 Çal MYO Gıda Teknolojisi Not Ortalama Hesaplayıcısı")
st.markdown("Pamukkale Üniversitesi (PAÜ) mutlak değerlendirme sistemi ve harf notu tablosuna göre ders geçme durumunuzu hesaplayın.")
st.divider()

# Ağırlık Ayarları (Varsayılan %40 Vize - %60 Final)
st.subheader("1. Sınav Ağırlıkları (%)")
col_w1, col_w2 = st.columns(2)
with col_w1:
    vize_agirlik = st.number_input("Vize Ağırlığı (%)", min_value=0, max_value=100, value=40, step=5)
with col_w2:
    final_agirlik = st.number_input("Final Ağırlığı (%)", min_value=0, max_value=100, value=60, step=5)

if vize_agirlik + final_agirlik != 100:
    st.error("⚠️ Vize ve Final ağırlıklarının toplamı **100** olmalıdır!")
else:
    # Not Girişleri
    st.subheader("2. Sınav Notlarınız")
    col_n1, col_n2 = st.columns(2)
    with col_n1:
        vize = st.number_input("Vize Notu (0 - 100)", min_value=0.0, max_value=100.0, value=50.0, step=1.0)
    with col_n2:
        final = st.number_input("Final / Bütünleme Notu (0 - 100)", min_value=0.0, max_value=100.0, value=50.0, step=1.0)

    # Hesaplama Butonu
    if st.button("Notumu Hesapla", type="primary", use_container_width=True):
        ortalama = (vize * (vize_agirlik / 100)) + (final * (final_agirlik / 100))
        yuvarlanmis_ort = round(ortalama)

        # PAÜ Harf Notu ve Durum Belirleme (Final barajı 30)
        if final < 30:
            harf = "F1"
            katsayi = 0.00
            durum = "Başarısız (Final Notu 30 Barajının Altında)"
            renk = "error"
        elif yuvarlanmis_ort >= 95:
            harf, katsayi, durum, renk = "A1", 4.00, "Geçer Not", "success"
        elif yuvarlanmis_ort >= 90:
            harf, katsayi, durum, renk = "A2", 3.75, "Geçer Not", "success"
        elif yuvarlanmis_ort >= 85:
            harf, katsayi, durum, renk = "A3", 3.50, "Geçer Not", "success"
        elif yuvarlanmis_ort >= 80:
            harf, katsayi, durum, renk = "B1", 3.25, "Geçer Not", "success"
        elif yuvarlanmis_ort >= 75:
            harf, katsayi, durum, renk = "B2", 3.00, "Geçer Not", "success"
        elif yuvarlanmis_ort >= 70:
            harf, katsayi, durum, renk = "B3", 2.75, "Geçer Not", "success"
        elif yuvarlanmis_ort >= 65:
            harf, katsayi, durum, renk = "C1", 2.50, "Geçer Not", "success"
        elif yuvarlanmis_ort >= 60:
            harf, katsayi, durum, renk = "C2", 2.25, "Koşullu Geçer", "warning"
        elif yuvarlanmis_ort >= 55:
            harf, katsayi, durum, renk = "D1", 2.00, "Koşullu Geçer", "warning"
        elif yuvarlanmis_ort >= 50:
            harf, katsayi, durum, renk = "D2", 1.75, "Koşullu Geçer", "warning"
        else:
            harf, katsayi, durum, renk = "F1", 0.00, "Başarısız", "error"

        st.divider()
        st.subheader("📊 Hesaplama Sonucu")

        m1, m2, m3 = st.columns(3)
        m1.metric("Ham Ortalama", f"{ortalama:.2f}")
        m2.metric("Harf Notu", harf)
        m3.metric("Katsayı", f"{katsayi:.2f}")

        if renk == "success":
            st.success(f"**Durum:** {durum} 🎉")
        elif renk == "warning":
            st.warning(f"**Durum:** {durum} (Genel ortalamanızın en az 2.00 / 2.30 olması gerekir)")
        else:
            st.error(f"**Durum:** {durum} ❌")

# Bilgilendirme Tablosu
with st.expander("📋 PAÜ Harf Notu Skalası ve Kurallar"):
    st.markdown("""
    * **Final Barajı:** Final veya bütünleme sınavından **en az 30** alınması zorunludur. 30'un altındaki notlar ortalama ne olursa olsun **F1** ile başarısız sayılır.
    * **A1 (95-100):** 4.00 | **A2 (90-94):** 3.75 | **A3 (85-89):** 3.50
    * **B1 (80-84):** 3.25 | **B2 (75-79):** 3.00 | **B3 (70-74):** 2.75
    * **C1 (65-69):** 2.50 | **C2 (60-64):** 2.25 *(Koşullu)*
    * **D1 (55-59):** 2.00 *(Koşullu)* | **D2 (50-54):** 1.75 *(Koşullu)*
    * **F1 (0-49):** 0.00 *(Başarısız)*
    """)
