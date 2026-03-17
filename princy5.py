import streamlit as st
import streamlit.components.v1 as components

# Page setup
st.set_page_config(page_title="Happy Birthday Sister 🎉", layout="centered")

# Session control
if "page" not in st.session_state:
    st.session_state.page = 1

# ---------- PAGE 1 ----------
if st.session_state.page == 1:

    st.markdown("<h1 style='text-align: center; color:#ff4d6d;'>🎂 Happy Birthday Dear Sister 💖</h1>", unsafe_allow_html=True)

    st.markdown("""
    <div style='text-align:center; font-size:18px;'>
    💌 Dear Sister, <br><br>
    Tu meri life da sab ton special hissa ae ❤️ <br>
    Rabb kare tera har din khushi naal bhareya hove 😊 <br>
    Tu hamesha hassdi reh te success paandi reh ✨  
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if st.button("Open Your Surprise 🎁"):
        st.balloons()
        st.session_state.page = 2


# ---------- PAGE 2 ----------
elif st.session_state.page == 2:

    html_code = """<!DOCTYPE html>
<html>
<head>
<style>
body {
    display: flex;
    flex-direction: column;
    align-items: center;
    background: linear-gradient(135deg, #ff9a9e, #fad0c4);
    padding: 20px;
    min-height: 100vh;
    font-family: Arial, sans-serif;
}

.book {
    width: 90%;
    max-width: 650px;
    height: 420px;
    position: relative;
    perspective: 1500px;
}

.page {
    position: absolute;
    width: 100%;
    height: 100%;
    display: flex;
}

/* Single Page */
.single {
    justify-content: center;
    align-items: center;
    background: linear-gradient(135deg, #ffffff, #ffe6f0);
    border-radius: 15px;
    padding: 20px;
    transform-origin: left;
    transition: transform 1s;
    box-shadow: 0 10px 25px rgba(0,0,0,0.2);
    text-align: center;
}

/* Double Page */
.double {
    background: linear-gradient(135deg, #fff0f5, #ffe6f0);
    border-radius: 15px;
    overflow: hidden;
    transform-origin: left;
    transition: transform 1s;
    box-shadow: 0 10px 25px rgba(0,0,0,0.2);
}

.left, .right {
    width: 50%;
    padding: 25px;
    font-size: 16px;
}

.left {
    border-right: 2px solid #ffb6c1;
    background: #fff5f8;
}

.right {
    background: #ffeef3;
}

h2 {
    color: #ff4d6d;
}

h3 {
    color: #e63950;
}

p {
    color: #444;
    font-size: 15px;
}

.flipped {
    transform: rotateY(-180deg);
}

button {
    margin-top: 25px;
    padding: 12px 28px;
    border: none;
    background: linear-gradient(135deg, #ff4d6d, #ff758f);
    color: white;
    border-radius: 25px;
    font-size: 16px;
    cursor: pointer;
    box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

button:hover {
    background: linear-gradient(135deg, #e63950, #ff4d6d);
}
</style>
</head>

<body>

<div class="book">

<!-- Page 1 -->
<div class="page single" id="p1" style="z-index:3;">
    <div>
        <h2>🎂 Happy Birthday Sister 💖</h2>
        <p>Tu meri duniya da sab ton pyara hissa ae 😊</p>
    </div>
</div>

<!-- Page 2 (Double) -->
<div class="page double" id="p2" style="z-index:2;">
    <div class="left">
        <h3>✨ Wishes ✨</h3>
        <p>Rabb kare tere sapne pure hon 🌸</p>
        <p>Teri life vich hamesha khushiyan aavan 💕</p>
    </div>
    <div class="right">
        <h3>💖 Stay Happy</h3>
        <p>Tu hamesha hassdi reh 💫</p>
        <p>Tu meri strongest support ae ❤️</p>
    </div>
</div>

<!-- Page 3 -->
<div class="page single" id="p3" style="z-index:1;">
    <div>
        <h2>🙏 Thank You 💖</h2>
        <p>For being the best sister ever 😊</p>
    </div>
</div>

</div>

<button onclick="nextPage()">Next ➡️</button>

<script>
let current = 1;

function nextPage() {
    if (current === 1) {
        document.getElementById("p1").classList.add("flipped");
        current++;
    } else if (current === 2) {
        document.getElementById("p2").classList.add("flipped");
        current++;
    }
}
</script>

</body>
</html>"""

    components.html(html_code, height=900, scrolling=True)
