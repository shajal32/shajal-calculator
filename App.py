import streamlit as st
import math

# পেজের টাইটেল, আইকন ও লেআউট সেটআপ
st.set_page_config(page_title="Shajal's Pro Calculator", page_icon="🧮", layout="centered")

# কাস্টম CSS দিয়ে সুন্দর রঙ ও বাটন ডিজাইন
st.markdown("""
    <style>
    .main-title {
        text-align: center;
        color: #1E88E5;
        font-size: 36px;
        font-weight: bold;
        margin-bottom: 5px;
    }
    .sub-title {
        text-align: center;
        color: #666;
        font-size: 16px;
        margin-bottom: 25px;
    }
    div.stButton > button {
        width: 100%;
        border-radius: 10px;
        height: 48px;
        font-weight: bold;
        font-size: 16px;
        border: 1px solid #1E88E5;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🧮 Shajal\'s Pro Calculator</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Modern Scientific Web Calculator</div>', unsafe_allow_html=True)

# হিসাবের হিস্ট্রি জমা রাখার ব্যবস্থা
if "history" not in st.session_state:
    st.session_state.history = []

# সাইডবারে হিস্ট্রি দেখানো
with st.sidebar:
    st.header("📜 Calculation History")
    if st.session_state.history:
        for item in reversed(st.session_state.history):
            st.info(item)
        if st.button("Clear History"):
            st.session_state.history = []
            st.rerun()
    else:
        st.write("No calculations yet.")

# দুটি কলামে ইনপুট বক্স
col1, col2 = st.columns(2)
with col1:
    num1 = st.number_input("First Number (X)", value=0.0, format="%.4f")
with col2:
    num2 = st.number_input("Second Number (Y)", value=0.0, format="%.4f")

st.write("### Select Operation:")

# বাটন গ্রিড (সারি ১)
b1, b2, b3, b4 = st.columns(4)
res = None
expr = ""

if b1.button("➕ Add"):
    res = num1 + num2
    expr = f"{num1} + {num2} = {res}"
if b2.button("➖ Sub"):
    res = num1 - num2
    expr = f"{num1} - {num2} = {res}"
if b3.button("✖️ Mul"):
    res = num1 * num2
    expr = f"{num1} × {num2} = {res}"
if b4.button("➗ Div"):
    if num2 != 0:
        res = num1 / num2
        expr = f"{num1} ÷ {num2} = {res}"
    else:
        st.error("❌ Cannot divide by zero!")

# বাটন গ্রিড (সারি ২ - সায়েন্টিফিক)
b5, b6, b7, b8 = st.columns(4)
if b5.button("📊 %"):
    res = (num1 * num2) / 100
    expr = f"{num1}% of {num2} = {res}"
if b6.button("⚡ X^Y"):
    res = num1 ** num2
    expr = f"{num1} ^ {num2} = {res}"
if b7.button("🔲 X²"):
    res = num1 ** 2
    expr = f"{num1}² = {res}"
if b8.button("√X"):
    if num1 >= 0:
        res = math.sqrt(num1)
        expr = f"√{num1} = {res}"
    else:
        st.error("❌ Negative number!")

# বাটন গ্রিড (সারি ৩ - ত্রিকোণমিতি ও লগ)
b9, b10, b11, b12 = st.columns(4)
if b9.button("sin(X)"):
    res = math.sin(math.radians(num1))
    expr = f"sin({num1}°) = {res:.4f}"
if b10.button("cos(X)"):
    res = math.cos(math.radians(num1))
    expr = f"cos({num1}°) = {res:.4f}"
if b11.button("tan(X)"):
    res = math.tan(math.radians(num1))
    expr = f"tan({num1}°) = {res:.4f}"
if b12.button("log10(X)"):
    if num1 > 0:
        res = math.log10(num1)
        expr = f"log10({num1}) = {res:.4f}"
    else:
        st.error("❌ Number must be > 0!")

# ফলাফল দেখানো ও হিস্ট্রিতে যোগ করা
if res is not None:
    st.success(f"### ✅ Result: {res}")
    st.session_state.history.append(expr)
