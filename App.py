import streamlit as st
import math
import random
import re

st.set_page_config(
    page_title="Shajal Web's Scientific Calculator",
    page_icon="🧮",
    layout="centered"
)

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

# 3D বেভেল বডি, গ্রিড প্যাটার্ন সাদা ডিসপ্লে ও মোবাইল রেসপন্সিভ CSS
st.markdown("""
<style>
.block-container {
    max-width: 420px !important;
    padding-top: 1rem !important;
    padding-bottom: 1rem !important;
}
[data-testid="stHorizontalBlock"] {
    gap: 6px !important;
    margin-bottom: -10px !important;
    flex-wrap: nowrap !important;
}
[data-testid="column"], [data-testid="stColumn"] {
    min-width: 0px !important;
    flex: 1 1 0px !important;
    width: auto !important;
}
.calc-title {
    text-align: center;
    font-size: 19px;
    font-weight: 800;
    color: #1c1c1e;
    margin-bottom: 8px;
    font-family: 'Segoe UI', Arial, sans-serif;
    letter-spacing: 0.3px;
}
.calc-body-top {
    background: linear-gradient(145deg, #2b2b2e, #1a1a1c);
    border: 2px solid #3a3a3e;
    border-radius: 16px;
    padding: 12px;
    margin-bottom: 12px;
    box-shadow: 0 10px 20px rgba(0, 0, 0, 0.4), inset 0 2px 3px rgba(255, 255, 255, 0.12);
}
.recessed-screen {
    background-color: #f4f7f9;
    background-image:
        linear-gradient(to right, rgba(0, 0, 0, 0.04) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(0, 0, 0, 0.04) 1px, transparent 1px);
    background-size: 12px 12px;
    border: 3px solid #121214;
    border-radius: 10px;
    padding: 8px 12px;
    box-shadow: inset 0 4px 8px rgba(0, 0, 0, 0.35), 0 1px 1px rgba(255, 255, 255, 0.15);
}
.screen-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 3px;
}
.status-badge {
    display: inline-block;
    border: 1px solid #b0bec5;
    background-color: rgba(255, 255, 255, 0.75);
    color: #455a64;
    font-size: 10px;
    font-weight: bold;
    padding: 2px 6px;
    border-radius: 4px;
    letter-spacing: 0.5px;
    font-family: 'Segoe UI', Arial, sans-serif;
}
.top-line {
    text-align: right;
    font-size: 14px;
    color: #546e7a;
    min-height: 18px;
    font-family: 'Segoe UI', Arial, sans-serif;
}
.main-digits {
    text-align: right;
    color: #111111;
    font-size: 34px;
    font-weight: 800;
    font-family: 'Segoe UI', Arial, sans-serif;
    line-height: 1.15;
    overflow-x: auto;
}

/* 3D ডার্ক বাটন */
div.stButton > button {
    width: 100% !important;
    min-width: 100% !important;
    border-radius: 8px !important;
    height: 42px !important;
    min-height: 34px !important;
    font-size: 14px !important;
    font-weight: bold !important;
    background: linear-gradient(180deg, #3c3c40 0%, #262629 100%) !important;
    color: #ffffff !important;
    border: 1px solid #18181a !important;
    box-shadow: 0 3px 0 #121214, 0 5px 7px rgba(0, 0, 0, 0.35), inset 0 1px 1px rgba(255, 255, 255, 0.2) !important;
    transition: all 0.08s ease !important;
    padding: 0px !important;
}
div.stButton > button:hover {
    background: linear-gradient(180deg, #48484d 0%, #2f2f33 100%) !important;
}
div.stButton > button:active {
    transform: translateY(2px) !important;
    box-shadow: 0 1px 0 #121214, 0 2px 3px rgba(0, 0, 0, 0.3) !important;
}

/* 3D লাল বাটন (সংখ্যা, AC, =) */
div.stButton > button[kind="primary"] {
    background: linear-gradient(180deg, #ef5350 0%, #c62828 100%) !important;
    color: #ffffff !important;
    border: 1px solid #8e0000 !important;
    box-shadow: 0 3px 0 #7f0000, 0 5px 7px rgba(0, 0, 0, 0.35), inset 0 1px 1px rgba(255, 255, 255, 0.35) !important;
}
div.stButton > button[kind="primary"]:hover {
    background: linear-gradient(180deg, #f44336 0%, #d32f2f 100%) !important;
}
div.stButton > button[kind="primary"]:active {
    transform: translateY(2px) !important;
    box-shadow: 0 1px 0 #7f0000, 0 2px 3px rgba(0, 0, 0, 0.3) !important;
}

.bottom-hist {
    text-align: right;
    font-size: 12px;
    color: #666666;
    min-height: 18px;
    margin-top: 10px;
    font-family: 'Segoe UI', Arial, sans-serif;
}

/* মোবাইল স্ক্রিনের জন্য কম্প্যাক্ট সাইজ */
@media (max-width: 600px) {
    .block-container {
        max-width: 350px !important;
        padding-left: 0.5rem !important;
        padding-right: 0.5rem !important;
        padding-top: 0.5rem !important;
    }
    [data-testid="stHorizontalBlock"] {
        gap: 4px !important;
        margin-bottom: -12px !important;
    }
    .calc-title {
        font-size: 16px !important;
        margin-bottom: 6px !important;
    }
    .calc-body-top {
        padding: 8px !important;
        border-radius: 12px !important;
        margin-bottom: 8px !important;
    }
    .recessed-screen {
        padding: 6px 10px !important;
    }
    .main-digits {
        font-size: 26px !important;
    }
    div.stButton > button {
        height: 35px !important;
        font-size: 12px !important;
        border-radius: 6px !important;
        box-shadow: 0 2px 0 #121214, 0 3px 5px rgba(0, 0, 0, 0.3) !important;
    }
    div.stButton > button[kind="primary"] {
        box-shadow: 0 2px 0 #7f0000, 0 3px 5px rgba(0, 0, 0, 0.3) !important;
    }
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
        def cbrt_fn(x): return math.copysign(abs(x) ** (1 / 3), x)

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
