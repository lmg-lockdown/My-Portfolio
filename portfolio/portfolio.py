import streamlit as st

st.title("**MY PORTFOLIO**")
with st.sidebar:
    st.title("**MY DASHBOARD**")
    page = st.selectbox(
        "Choose Section",
        ["Home", "About", "Skills", "Projects", "Contact"]
    )
if page=="Home":
    st.header("**WELCOME**")
    st.write("**THIS IS MY PORTFOLIO**")
elif page=="About":
    st.title("Christian Derrick Bonzoh")
    st.image('/home/lmg-lockdown/Downloads/ras.jpeg',width=250)
    st.subheader("Aspiring Web Developer | Ghana 🇬🇭")
    st.header("About Me")
    st.write("""
    I am a beginner web developer from Ghana who is passionate about
    building websites and web applications. I am currently learning
    Python, HTML, CSS, JavaScript and Streamlit.
    """)
    st.write("**✅ I am from Ghana 🇬🇭 and i graduated from St.Marys Boys Senior High School in the year 2025.**")
elif page=="Skills":    
    st.header("Skills")

    st.write("✅ Python")
    st.write("✅ HTML")
    st.write("✅ CSS")
    st.write("✅ JavaScript")
    st.write("✅ Streamlit")


elif page=="Projects":
        st.header("Projects")

        st.write("""
        🔹 Personal Portfolio Website

        🔹 godsway-academy.streamlit.app

        🔹 Streamlit Applications
        """)
elif page=="Contact":
    st.header("**contact details**")
    st.subheader("**you can contact me on**")
    st.write("*+233592882841*")
    st.subheader("**you can email me on**")
    st.write("*christianbonzoh@gmail.com*")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #0f2027, #203a43, #2c5364);
    color: white;
}
</style>
""", unsafe_allow_html=True)