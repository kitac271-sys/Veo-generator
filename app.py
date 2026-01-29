import streamlit as st

st.set_page_config(page_title="Veo Affiliate Pro", page_icon="💰")

st.title("🎬 Veo TikTok Affiliate Generator")
st.markdown("Buat prompt video review dan tulis naskah dialog Anda di sini.")

# Pilihan Mode
mode = st.radio("Pilih Mode Video:", ["Review Produk (TikTok)", "Cinematic Umum"])

st.markdown("---")

if mode == "Review Produk (TikTok)":
    st.subheader("🤳 Detail Konten TikTok")
    
    col1, col2 = st.columns(2)
    with col1:
        produk = st.text_input("Nama Produk", placeholder="Contoh: Serum Wajah Glowing")
        gender = st.selectbox("Subjek Model", ["Seorang wanita", "Seorang pria", "Remaja laki-laki", "Remaja perempuan"])
    with col2:
        ekspresi = st.selectbox("Ekspresi Model", ["Ramah & Ceria", "Sangat Antusias/Enerjik", "Tenang & Profesional", "Elegan"])
        latar = st.selectbox("Latar Tempat", ["Kamar Tidur Estetik", "Meja Rias", "Depan Cermin", "Ruang Tamu Minimalis", "Outdoor/Taman"])

    # KOLOM NASKAH DIALOG
    st.markdown("---")
    st.subheader("📝 Naskah Dialog (Script)")
    naskah_anda = st.text_area("Tulis naskah dialog Anda di sini untuk referensi:", 
                               placeholder="Contoh: Halo guys! Hari ini aku mau review produk yang lagi viral banget...",
                               height=150)

    if st.button("🚀 Generate TikTok Review Prompt"):
        # Prompt yang memaksa model AI terlihat berbicara sesuai durasi naskah
        prompt_afiliasi = (
            f"A vertical 9:16 TikTok vlog style. {gender} standing in a {latar}, "
            f"looking directly at the camera with {ekspresi} expression. "
            f"The subject is holding a {produk} and gesturing towards it. "
            f"Mouth moving naturally in sync with a continuous speech, clear facial expressions. "
            f"Soft ring-light lighting, cinematic high-quality skin textures, 4k, 60fps."
        )
        st.success("✅ Prompt Video Siap!")
        st.code(prompt_afiliasi)
        
        if naskah_anda:
            st.info("💡 Jangan lupa gunakan naskah di atas saat mengisi suara (Voiceover) di TikTok!")

else:
    # Mode Cinematic Umum
    st.subheader("🎥 Pengaturan Cinematic")
    subject = st.text_input("Subjek Utama")
    action = st.text_input("Aksi")
    camera = st.selectbox("Sudut Kamera", ["Cinematic Wide", "Extreme Close-up", "Drone Shot"])
    
    if st.button("✨ Generate Cinematic Prompt"):
        hasil = f"{camera} shot of {subject} {action}. Highly detailed, 4k, smooth motion."
        st.code(hasil)

st.markdown("---")
st.caption("Setelah video jadi, masukkan ke TikTok dan bacakan naskah Anda menggunakan fitur Voiceover.")


