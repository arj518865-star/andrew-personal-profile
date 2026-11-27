import streamlit as st
import base64

st.set_page_config(
    page_title="Andrew | Personal Portfolio",
    page_icon="👤",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Profile photo is embedded in this file, so no separate image file is needed.
PROFILE_PHOTO = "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"
photo_bytes = base64.b64decode(PROFILE_PHOTO)

st.markdown("""
<style>
.stApp { background-color: #101010; color: #f5f5f5; }
.block-container { max-width: 850px; padding-top: 1.5rem; padding-bottom: 3rem; }
h1, h2, h3, p, label { color: #f5f5f5; }
[data-testid="stSelectbox"] { margin-bottom: 1rem; }
[data-testid="stImage"] img { border-radius: 14px; }
div[data-testid="stAlert"] { border-radius: 12px; }
@media (max-width: 600px) {
  .block-container { padding-left: 1rem; padding-right: 1rem; }
  h1 { font-size: 1.8rem !important; }
}
</style>
""", unsafe_allow_html=True)

pages = [
    "Home", "About Me", "Personal Information", "Education",
    "Skills", "Hobbies", "Favorites", "Goals"
]

# Navigation is on the main screen so it is easy to find on a phone.
st.title("ANDREW'S PERSONAL PORTFOLIO")
page = st.selectbox("Choose a page", pages, index=0)
st.markdown("---")

image_urls = {
    "About Me": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?w=1200",
    "Personal Information": "https://images.unsplash.com/photo-1497366754035-f200968a6e72?w=1200",
    "Education": "https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=1200",
    "Skills": "https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=1200",
    "Hobbies": "https://images.unsplash.com/photo-1511512578047-dfb367046420?w=1200",
    "Favorites": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=1200",
    "Goals": "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=1200",
}

def page_image(name):
    url = image_urls.get(name)
    if url:
        st.image(url, use_container_width=True)

if page == "Home":
    st.image(photo_bytes, width=260)
    st.title("LEE ANDREW N. ORTEGA")
    st.subheader("Mechanical Engineering Student | NEMSU")
    st.write("Welcome to my personal portfolio!")
    st.write("I enjoy playing billiards and musical instruments. I also love cooking and fishing whenever I have free time.")
    st.info("Use the 'Choose a page' menu above to explore my profile.")

elif page == "About Me":
    st.title("ABOUT ME")
    page_image(page)
    st.write("My name is Lee Andrew N. Ortega, also known as Andrew. I enjoy playing billiards and musical instruments. I also love fishing whenever I have free time.")
    st.subheader("Personality")
    st.write("Easy to communicate with and approachable.")
    st.subheader("Strength")
    st.write("My family is my motivation.")
    st.subheader("Weakness")
    st.write("Calculus is challenging for me, and I am working to improve.")

elif page == "Personal Information":
    st.title("PERSONAL INFORMATION")
    page_image(page)
    st.write("**Full Name:** Lee Andrew N. Ortega")
    st.write("**Nickname:** Andrew")
    st.write("**Age:** 19")
    st.write("**Date of Birth:** March 15, 2007")
    st.write("**Place of Birth:** Hinatuan, Surigao del Sur")
    st.write("**Gender:** Male")
    st.write("**Nationality:** Filipino")
    st.write("**Civil Status:** Single")
    st.write("**Religion:** Christian")
    st.caption("For privacy, your phone number, email, and full home address are not displayed publicly.")

elif page == "Education":
    st.title("EDUCATIONAL BACKGROUND")
    page_image(page)
    st.subheader("My Academic Journey")
    st.write("**Elementary:** Hinatuan South Central Elementary School")
    st.write("**Junior High School:** Hinatuan National Comprehensive High School")
    st.write("**Senior High School:** Hinatuan National Comprehensive High School")
    st.write("**Strand:** General Academic Strand (GAS)")
    st.write("**College:** North Eastern Mindanao State University (NEMSU)")
    st.write("**Course:** Mechanical Engineering")
    st.write("**Year Level:** Second Year")

elif page == "Skills":
    st.title("MY SKILLS")
    page_image(page)
    for skill in ["Culinary Skills", "Sports", "Driving", "Playing Musical Instruments"]:
        st.markdown("- " + skill)

elif page == "Hobbies":
    st.title("HOBBIES AND INTERESTS")
    page_image(page)
    st.write("🎱 Playing Billiards")
    st.write("🎸 Playing Guitar")
    st.write("🍳 Cooking")
    st.write("🎣 Fishing")

elif page == "Favorites":
    st.title("MY FAVORITES")
    page_image(page)
    st.write("🖤 **Favorite Color:** Black")
    st.write("🍔 **Favorite Food:** Burger")
    st.write("📚 **Favorite Subject:** Calculus")
    st.write("🎱 **Favorite Sport:** Billiards")
    st.write("🎵 **Favorite Music Artist:** Geo Ong")
    st.write("🎬 **Favorite Movie:** None")

elif page == "Goals":
    st.title("GOALS AND ASPIRATIONS")
    page_image(page)
    st.subheader("Short-Term Goal")
    st.write("To become a good student.")
    st.subheader("Long-Term Goal")
    st.write("To become a provider for my family.")
    st.subheader("Dream Career")
    st.write("Mechanical Engineer")
    st.markdown("---")
    st.header("MY MOTTO IN LIFE")
    st.write("*If you can't do it, just quit.*")

st.markdown("---")
st.caption("© 2026 Lee Andrew N. Ortega | Personal Portfolio")
