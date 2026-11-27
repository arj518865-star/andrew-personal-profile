
import streamlit as st

st.set_page_config(
    page_title="Andrew | Personal Portfolio",
    page_icon="👤",
    layout="wide"
)

# DESIGN
st.markdown("""
<style>
.stApp {
    background-color: #101010;
    color: white;
}
[data-testid="stSidebar"] {
    background-color: #191919;
}
h1, h2, h3 {
    color: white;
}
</style>
""", unsafe_allow_html=True)

# IMAGES
images = {
    "Home": "https://images.unsplash.com/photo-1497250681960-ef046c08a56e",
    "About Me": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee",
    "Personal Information": "https://images.unsplash.com/photo-1497366754035-f200968a6e72",
    "Education": "https://images.unsplash.com/photo-1523050854058-8df90110c9f1",
    "Skills": "https://images.unsplash.com/photo-1581091226825-a6a2a5aee158",
    "Hobbies": "https://images.unsplash.com/photo-1511512578047-dfb367046420",
    "Favorites": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd",
    "Goals": "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab"
}

# SIDEBAR
st.sidebar.title("ANDREW")
st.sidebar.caption("PERSONAL PORTFOLIO")
st.sidebar.image("profile.jpg", use_container_width=True)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "About Me",
        "Personal Information",
        "Education",
        "Skills",
        "Hobbies",
        "Favorites",
        "Goals"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("LEE ANDREW N. ORTEGA")
st.sidebar.caption("Mechanical Engineering Student")

# PAGE IMAGE
def page_image(name):
    st.image(images[name], use_container_width=True)

# HOME
if page == "Home":
    st.title("WELCOME TO MY PERSONAL WEBSITE")
    st.image("profile.jpg", width=250)
    st.header("LEE ANDREW N. ORTEGA")
    st.subheader("Mechanical Engineering Student | NEMSU")

    st.write("""
    Hello! Welcome to my personal portfolio.

    I am Andrew, a second-year Mechanical Engineering
    student who enjoys billiards, music, cooking, and fishing.

    This website tells you more about my life, education,
    interests, skills, and future dreams.
    """)

    st.info("Explore the navigation menu to know more about me.")

# ABOUT ME
elif page == "About Me":
    st.title("ABOUT ME")
    page_image("About Me")

    st.write("""
    My name is Lee Andrew N. Ortega, also known as Andrew.

    I enjoy playing billiards and musical instruments.
    I also love fishing whenever I have free time.

    I am an approachable person who enjoys communicating
    and connecting with other people.
    """)

    st.subheader("My Personality")
    st.write("Easy to communicate with and approachable.")

    st.subheader("My Strength")
    st.write("My family motivates me to become better.")

    st.subheader("My Weakness")
    st.write("Calculus is challenging, but I am willing to improve.")

# PERSONAL INFORMATION
elif page == "Personal Information":
    st.title("PERSONAL INFORMATION")
    page_image("Personal Information")

    st.write("**Full Name:** Lee Andrew N. Ortega")
    st.write("**Nickname:** Andrew")
    st.write("**Age:** 19")
    st.write("**Date of Birth:** March 15, 2007")
    st.write("**Place of Birth:** Hinatuan, Surigao del Sur")
    st.write("**Gender:** Male")
    st.write("**Nationality:** Filipino")
    st.write("**Civil Status:** Single")

# EDUCATION
elif page == "Education":
    st.title("EDUCATIONAL BACKGROUND")
    page_image("Education")

    st.subheader("My Academic Journey")

    st.write("**Elementary School**")
    st.write("Hinatuan South Central Elementary School")

    st.write("**Junior High School**")
    st.write("Hinatuan National Comprehensive High School")

    st.write("**Senior High School**")
    st.write("Hinatuan National Comprehensive High School")

    st.write("**Strand:** General Academic Strand (GAS)")

    st.write("**College:** North Eastern Mindanao State University")
    st.write("**Course:** Mechanical Engineering")
    st.write("**Year Level:** Second Year")

# SKILLS
elif page == "Skills":
    st.title("MY SKILLS")
    page_image("Skills")

    skills = [
        "Culinary Skills",
        "Sports",
        "Driving",
        "Playing Musical Instruments"
    ]

    for skill in skills:
        st.success("✓ " + skill)

# HOBBIES
elif page == "Hobbies":
    st.title("MY HOBBIES AND INTERESTS")
    page_image("Hobbies")

    st.write("🎱 Playing Billiards")
    st.write("🎸 Playing Guitar")
    st.write("🍳 Cooking")
    st.write("🎣 Fishing")

# FAVORITES
elif page == "Favorites":
    st.title("MY FAVORITES")
    page_image("Favorites")

    st.write("🖤 Favorite Color: Black")
    st.write("🍔 Favorite Food: Burger")
    st.write("📚 Favorite Subject: Calculus")
    st.write("🎱 Favorite Sport: Billiards")
    st.write("🎵 Favorite Music Artist: Geo Ong")
    st.write("🎬 Favorite Movie: None")

# GOALS
elif page == "Goals":
    st.title("GOALS AND ASPIRATIONS")
    page_image("Goals")

    st.subheader("Short-Term Goal")
    st.write("To become a good and responsible student.")

    st.subheader("Long-Term Goal")
    st.write("To become a successful person who can provide for my family.")

    st.subheader("Dream Career")
    st.write("Mechanical Engineer")

    st.markdown("---")
    st.header("MY MOTTO IN LIFE")
    st.write('"If you can\'t do it, just quit."')

# FOOTER
st.markdown("---")
st.caption("© 2026 Lee Andrew N. Ortega | Personal Portfolio")
