import streamlit as st

# Konfigurasi halaman agar terlihat seperti aplikasi profesional
st.set_page_config(page_title="Veo Pro Generator", page_icon="🎬")

st.title("🎬 Veo Pro Prompt Generator")
st.markdown("---")

# Bagian Input Utama
st.subheader("🚀 Ide Dasar")
col_sub, col_act = st.columns(2)
with col_sub:
    subject = st.text_input("Siapa/Apa objeknya?", placeholder="Contoh: Naga mekanik")
with col_act:
    action = st.text_input("Sedang melakukan apa?", placeholder="Contoh: Terbang rendah")

location = st.text_input("Lokasi / Latar Belakang", placeholder="Contoh: Di atas kota Jakarta tahun 2077")

st.markdown("---")

# Bagian Detail Sinematik
st.subheader("🎥 Pengaturan Kamera & Visual")
c1, c2 = st.columns(2)

with c1:
    camera = st.selectbox("Sudut Kamera (Angle)", [
        "Cinematic Wide Shot", 
        "Extreme Close-up", 
        "Low Angle (Heroic)", 
        "Bird's Eye View", 
        "Drone Orbit Shot",
        "Handheld POV"
    ])
    motion = st.selectbox("Gerakan (Motion)", [
        "Slow Motion", 
        "Fast Motion", 
        "Static (Diam)", 
        "Time-lapse",
        "Smooth Tracking"
    ])

with c2:
    lighting = st.selectbox("Pencahayaan (Lighting)", [
        "Golden Hour (Sunlight)", 
        "Cyberpunk Neon", 
        "Moody Dramatic Shadows", 
        "Soft Studio Lighting",
        "Volumetric Foggy Light"
    ])
    style = st.selectbox("Gaya Visual (Style)", [
        "Hyper-Realistic (Photo)", 
        "Digital Art / 3D Render", 
        "Anime / Studio Ghibli", 
        "Vintage 16mm Film",
        "Oil Painting"
    ])

st.markdown("---")

# Tombol Eksekusi
if st.button("🔥 GENERATE PROMPT SEKARANG"):
    if subject and action:
        # Rumus Prompt Rahasia agar Veo memberikan hasil maksimal
        prompt_final = (
            f"{camera} of {subject} {action} in {location}. "
            f"Camera movement: {motion}. Lighting: {lighting}. "
            f"Visual Style: {style}. High-end cinematography, 8k resolution, "
            f"highly detailed textures, masterpiece, smooth fluid physics."
        )
        
        st.success("✅ Prompt Berhasil Dibuat!")
        
        # Kotak hasil yang bisa langsung di-copy
        st.text_area("Salin Prompt di Bawah Ini:", value=prompt_final, height=150)
        
        st.info("💡 Tips: Klik ikon kertas di pojok kanan atas kotak teks di atas untuk menyalin.")
    else:
        st.warning("⚠️ Mohon isi Subjek dan Aksinya dulu ya!")

# Footer sederhana
st.markdown("---")
st.caption("Dibuat khusus untuk Google Veo | © 2024 Prompt App")

