import streamlit as st
import random
import time
from streamlit_lottie import st_lottie
import requests


# Page setup
st.set_page_config(page_title="A Surprise for Dhairya 🎉", page_icon="🎁", layout="centered")

# Background confetti and styling
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #fef6e4, #ffe8cc);
        font-family: 'Poppins', sans-serif;
        text-align: center;
    }
    .title {
        font-size: 2.5rem;
        color: #ff6b6b;
        font-weight: 700;
        margin-bottom: 0;
    }
    .subtitle {
        font-size: 1.3rem;
        color: #333;
        margin-top: 0.5rem;
    }
    .msg {
        background-color: #fff;
        border-radius: 20px;
        padding: 25px;
        box-shadow: 0 5px 20px rgba(0,0,0,0.15);
        font-size: 1.2rem;
        line-height: 1.6;
        margin-top: 25px;
        color: #222;
    }
    </style>
""", unsafe_allow_html=True)

# Confetti-like animation using emojis
def confetti_line(width=35):
    symbols = ['✨', '🎉', '💫', '🎊', '🌸', '🌟', '💖', '🎈']
    return ''.join(random.choice(symbols) for _ in range(width))

# Header
st.markdown(f"<h1 class='title'>Hey Dhairya! 🎉</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>Someone special wanted to tell you something...</p>", unsafe_allow_html=True)

# Button reveal
# Button reveal
if st.button("Click here for your surprise 💌"):
    st.balloons()
    time.sleep(1.2)
    st.markdown(f"<p style='font-size:1.5rem;text-align:center;'>{confetti_line()}</p>", unsafe_allow_html=True)

    # Colorful and glowing message box ✨
    st.markdown("""
        <style>
        .glow-box {
            background: linear-gradient(135deg, #ffdde1, #ee9ca7, #fcb69f);
            border-radius: 25px;
            padding: 30px;
            box-shadow: 0 0 20px rgba(255, 100, 150, 0.6), 0 0 40px rgba(255, 170, 200, 0.3);
            text-align: center;
            color: #fff;
            font-size: 1.3rem;
            font-family: 'Poppins', sans-serif;
            line-height: 1.8;
            transition: transform 0.3s ease;
        }
        .glow-box:hover {
            transform: scale(1.03);
            box-shadow: 0 0 25px rgba(255, 255, 255, 0.8), 0 0 50px rgba(255, 150, 200, 0.5);
        }
        </style>

        <div class='glow-box'>
        I Loveee U mera Baccchhhaaaaaaa 💞<br><br>
        Thanks for bringing happiness into my life.  
        You’ve made me feel special in every possible way❤️✨ <br><br>
        The world’s a brighter, warmer place with you in it 💫<br><br>
        Mera Pyaara Dhairya ❤️✨<br><br>
        </div>
    """, unsafe_allow_html=True)

    st.markdown(f"<p style='font-size:1.5rem;text-align:center;'>{confetti_line()}</p>", unsafe_allow_html=True)


    # st.markdown(f"<p style='font-size:1.5rem;text-align:center;'>{confetti_line()}</p>", unsafe_allow_html=True)

# st.markdown("<br><br><p style='font-size:1rem;text-align:center;'>Made with 💚 by Simran</p>", unsafe_allow_html=True)
