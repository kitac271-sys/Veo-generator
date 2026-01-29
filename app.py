import streamlit as st

st.title("📹 Veo Prompt Generator")
st.write("Isi kolom di bawah untuk membuat prompt video!")

subject = st.text_input("Siapa/Apa objeknya?", "Astronot")
action = st.text_input("Sedang apa?", "berjalan di hutan neon")
style = st.selectbox("Gaya Visual", ["Cinematic", "Cyberpunk", "Anime", "Realistic"])

if st.button("Buat Prompt ✨"):
    hasil = f"A {style} video of {subject} {action}, high quality, 4k, smooth motion."
    st.success("Salin prompt ini:")
    st.code(hasil)
