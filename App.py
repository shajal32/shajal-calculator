import streamlit as st
import math
import random
import re

st.set_page_config(page_title="Shajal's Scientific Calculator", page_icon="🧮", layout="centered")

if "expr" not in st.session_state:
    st.session_state.expr = ""
if "top_expr" not in st.session_state:
    st.session_state.top_expr = ""
if "display_val" not in st.session_state:
    st.session_state.display_val = "0"
if "ans" not in st.session_state:
    st.session_state.ans = "0"
if "memory" not in st.session_state:
    st.session_state.memory = 0.0
if "angle_mode" not in st.session_state:
    st.session_state.angle_mode = "Deg"
if "last_history" not in st.session_state:
    st.session_state.last_history = ""

# বাটন পূর্ণ চওড়া ও গায়ে গায়ে রাখার CSS
st.markdown("""
<style>
.block-container {
    max-width: 420px !important;
    padding-top: 1.5rem !important;
}
[data-testid="stHorizontalBlock"] {
    gap: 5px !important;
    margin-bottom: -10px !important;
}
[data-testid="column"] {
    min-width: 0px !important;
    flex: 1 1 0px !important;
}
.calc-frame {
    border: 2px solid #333333;
    background-color: #ffffff;
    padding: 8px;
    border-radius: 4px;
    margin-bottom: 10px;
}
.top-line {
    text-align: right;
    font-size: 16px;
    color: #000000;
    min-height: 22px;
    font-family: Arial, sans-serif;
    padding-right: 4px;
}
.blue-screen {
    background-color: #36648b;
    color: #ffffff;
    text-align: right;
    font-size: 32px;
    font-weight: bold;
    padding: 6px 10px;
    font-family: Arial, sans-serif;
    border: 1px solid #274c6b;
    overflow-x: auto;
}
div.stButton > button {
    width: 100% !important;
    min-width: 100% !important;
    border-radius: 4px !important;
    height: 42px !important;
    font-size: 15px !important;
    font-weight: bold !important;
    border: 1px solid #9db2ce !important;
    background-color: #e6eef8 !important;
    color: #000000 !important;
    padding: 0px !important;
}
div.stButton > button:hover {
    background-color: #d0dff2 !important;
}
div.stButton > button[kind="primary"] {
    background-color: #aec2db !important;
    border: 1px solid #7f99ba !important;
    color: #000000 !important;
}
div.stButton > button[kind="primary"]:hover {
    background-color: #9bb3d1 !important;
}
.bottom-hist {
    text-align: right;
    font-size: 14px;
    color: #888888;
    min-height: 20px;
    margin-top: 14px;
    font-family: Arial, sans-serif;
}
</style>
""", unsafe_allow_html=True)

def evaluate_expr(expression, mode, last_ans):
    try:
        s = expression.replace("×", "*").replace("÷", "/").replace("^", "**")
        s = s.replace("π", f"({math.pi})").replace("Ans", f"({last_ans})")
        s = re.sub(r'\be\b', f"({math.e})", s)
        s = re.sub(r'(\d+(\.\d+)?)%', r'(\1/100)', s)
        s = re.sub(r'(\d+)!', r'math.factorial(\1)', s)

        def sin_fn(x): return math.sin(math.radians(x)) if mode == "Deg" else math.sin(x)
        def cos_fn(x): return math.cos(math.radians(x)) if mode == "Deg" else math.cos(x)
        def tan_fn(x): return math.tan(math.radians(x)) if mode == "Deg" else math.tan(x)
        def asin_fn(x): return math.degrees(math.asin(x)) if mode == "Deg" else math.asin(x)
        def acos_fn(x): return math.degrees(math.acos(x)) if mode == "Deg" else math.acos(x)
        def atan_fn(x): return math.degrees(math.atan(x)) if mode == "Deg" else math.atan(x)
        def cbrt_fn(x): return math.copysign(abs(x) ** (1/3), x)

        env = {
            "__builtins__": None,
            "sin": sin_fn, "cos": cos_fn, "tan": tan_fn,
            "asin": asin_fn, "acos": acos_fn, "atan": atan_fn,
            "ln": math.log, "log": math.log10,
            "sqrt": math.sqrt, "cbrt": cbrt_fn, "math": math
        }
        res = eval(s, env)
        if isinstance(res, float) and res.is_integer():
            return str(int(res))
        return str(round(res, 10)) if isinstance(res, float) else str(res)
    except Exception:
        return "Error"

def press_btn(label):
    if label == "AC":
        st.session_state.expr = ""
        st.session_state.top_expr = ""
        st.session_state.display_val = "0"
    elif label == "Back":
        st.session_state.expr = st.session_state.expr[:-1]
        st.session_state.display_val = st.session_state.expr if st.session_state.expr else "0"
    elif label == "=":
        if st.session_state.expr:
            res = evaluate_expr(st.session_state.expr, st.session_state.angle_mode, st.session_state.ans)
            st.session_state.top_expr = f"{st.session_state.expr} ="
            st.session_state.display_val = res
            if res != "Error":
                st.session_state.ans = res
                st.session_state.last_history = f"{st.session_state.expr} = {res}"
                st.session_state.expr = res
            else:
                st.session_state.expr = ""
    elif label in ["sin", "cos", "tan", "ln", "log"]:
        st.session_state.expr += f"{label}("
        st.session_state.display_val = st.session_state.expr
    elif label == "sin⁻¹":
        st.session_state.expr += "asin("
        st.session_state.display_val = st.session_state.expr
    elif label == "cos⁻¹":
        st.session_state.expr += "acos("
        st.session_state.display_val = st.session_state.expr
    elif label == "tan⁻¹":
        st.session_state.expr += "atan("
        st.session_state.display_val = st.session_state.expr
    elif label == "√x":
        st.session_state.expr += "sqrt("
        st.session_state.display_val = st.session_state.expr
    elif label == "³√x":
        st.session_state.expr += "cbrt("
        st.session_state.display_val = st.session_state.expr
    elif label == "ʸ√x":
        st.session_state.expr += "**(1/"
        st.session_state.display_val = st.session_state.expr
    elif label == "xʸ":
        st.session_state.expr += "^"
        st.session_state.display_val = st.session_state.expr
    elif label == "x²":
        st.session_state.expr += "^2"
        st.session_state.display_val = st.session_state.expr
    elif label == "x³":
        st.session_state.expr += "^3"
        st.session_state.display_val = st.session_state.expr
    elif label == "eˣ":
        st.session_state.expr += "e^"
        st.session_state.display_val = st.session_state.expr
    elif label == "10ˣ":
        st.session_state.expr += "10^"
        st.session_state.display_val = st.session_state.expr
    elif label == "1/x":
        st.session_state.expr += "1÷"
        st.session_state.display_val = st.session_state.expr
    elif label == "n!":
        st.session_state.expr += "!"
        st.session_state.display_val = st.session_state.expr
    elif label == "EXP":
        st.session_state.expr += "e+"
        st.session_state.display_val = st.session_state.expr
    elif label == "RND":
        rnd_val = str(round(random.random(), 6))
        st.session_state.expr += rnd_val
        st.session_state.display_val = st.session_state.expr
    elif label == "±":
        if st.session_state.expr.startswith("-"):
            st.session_state.expr = st.session_state.expr[1:]
        elif st.session_state.expr:
            st.session_state.expr = "-" + st.session_state.expr
        st.session_state.display_val = st.session_state.expr if st.session_state.expr else "0"
    elif label == "M+":
        try:
            st.session_state.memory += float(st.session_state.display_val)
        except Exception:
            pass
    elif label == "M-":
        try:
            st.session_state.memory -= float(st.session_state.display_val)
        except Exception:
            pass
    elif label == "MR":
        mem_str = str(int(st.session_state.memory)) if st.session_state.memory.is_integer() else str(st.session_state.memory)
        st.session_state.expr += mem_str
        st.session_state.display_val = st.session_state.expr
    else:
        st.session_state.expr += label
        st.session_state.display_val = st.session_state.expr

# উপরের ডিসপ্লে
st.markdown(f"""
<div class="calc-frame">
    <div class="top-line">{st.session_state.top_expr}</div>
    <div class="blue-screen">{st.session_state.display_val}</div>
</div>
""", unsafe_allow_html=True)

# প্রথম সারি: sin, cos, tan এবং Deg/Rad
r1_c1, r1_c2, r1_c3, r1_c4 = st.columns([1, 1, 1, 2])
if r1_c1.button("sin", key="r1_0", use_container_width=True):
    press_btn("sin"); st.rerun()
if r1_c2.button("cos", key="r1_1", use_container_width=True):
    press_btn("cos"); st.rerun()
if r1_c3.button("tan", key="r1_2", use_container_width=True):
    press_btn("tan"); st.rerun()
with r1_c4:
    mode_choice = st.radio("Angle", ["Deg", "Rad"], horizontal=True, label_visibility="collapsed",
                           index=0 if st.session_state.angle_mode == "Deg" else 1)
    if mode_choice != st.session_state.angle_mode:
        st.session_state.angle_mode = mode_choice
        st.rerun()

# বাকি ৯টি সারি
grid = [
    ["sin⁻¹", "cos⁻¹", "tan⁻¹", "π", "e"],
    ["xʸ", "x³", "x²", "eˣ", "10ˣ"],
    ["ʸ√x", "³√x", "√x", "ln", "log"],
    ["(", ")", "1/x", "%", "n!"],
    ["7", "8", "9", "+", "Back"],
    ["4", "5", "6", "-", "Ans"],
    ["1", "2", "3", "×", "M+"],
    ["0", ".", "EXP", "÷", "M-"],
    ["±", "RND", "AC", "=", "MR"]
]

darker_buttons = {"7", "8", "9", "4", "5", "6", "1", "2", "3", "0", ".", "AC", "="}

for r_i, row in enumerate(grid):
    cols = st.columns(5)
    for c_i, label in enumerate(row):
        b_type = "primary" if label in darker_buttons else "secondary"
        if cols[c_i].button(label, key=f"g_{r_i}_{c_i}", type=b_type, use_container_width=True):
            press_btn(label)
            st.rerun()

# নিচের ধূসর হিসাবের লাইন
st.markdown(f'<div class="bottom-hist">{st.session_state.last_history}</div>', unsafe_allow_html=True)

