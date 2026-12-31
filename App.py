import streamlit as st
import math
import random
import re

st.set_page_config(page_title="Shajal Web's Scientific Calculator", page_icon="🧮", layout="centered")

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

# মোবাইল ও কম্পিউটার রেসপন্সিভ 3D বেভেল বডি ও বাটন CSS
st.markdown("""
<style>
.block-container {
    max-width: 430px !important;
    padding-top: 1rem !important;
    padding-left: 0.75rem !important;
    padding-right: 0.75rem !important;
}

/* মোবাইলেও কলামগুলোকে নিচে নামতে না দিয়ে পাশাপাশি রাখা */
[data-testid="stHorizontalBlock"] {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    gap: 6px !important;
    margin-bottom: -8px !important;
}
[data-testid="column"], [data-testid="stColumn"] {
    min-width: 0px !important;
    width: auto !important;
    flex: 1 1 0px !important;
}

.calc-title {
    text-align: center;
    font-size: 20px;
    font-weight: 800;
    color: #1c1c1e;
    margin-bottom: 10px;
    font-family: 'Segoe UI', Arial, sans-serif;
    letter-spacing: 0.4px;
}
.calc-body-top {
    background: linear-gradient(145deg, #2b2b2e, #1a1a1c);
    border: 2px solid #3a3a3e;
    border-radius: 16px;
    padding: 12px;
    margin-bottom: 12px;
    box-shadow: 0 10px 20px rgba(0, 0, 0, 0.45), inset 0 2px 3px rgba(255, 255, 255, 0.12);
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
    box-shadow: inset 0 5px 10px rgba(0, 0, 0, 0.35), 0 1px 1px rgba(255, 255, 255, 0.15);
}
.screen-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 4px;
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
    overflow-x: auto;
    white-space: nowrap;
}
.main-digits {
    text-align: right;
    color: #111111;
    font-size: 34px;
    font-weight: 800;
    font-family: 'Segoe UI', Arial, sans-serif;
    line-height: 1.15;
    overflow-x: auto;
    white-space: nowrap;
}

/* 3D ডার্ক বাটন (ডেস্কটপ ও সাধারণ সাইজ) */
div.stButton > button {
    width: 100% !important;
    min-width: 0px !important;
    border-radius: 8px !important;
    height: 42px !important;
    min-height: 42px !important;
    font-size: 14px !important;
    font-weight: bold !important;
    background: linear-gradient(180deg, #3c3c40 0%, #262629 100%) !important;
    color: #ffffff !important;
    border: 1px solid #18181a !important;
    box-shadow: 0 3px 0 #121214, 0 5px 6px rgba(0, 0, 0, 0.35), inset 0 1px 1px rgba(255, 255, 255, 0.2) !important;
    transition: all 0.08s ease !important;
    padding: 0px !important;
}
div.stButton > button p {
    font-size: 14px !important;
    margin: 0px !important;
}
div.stButton > button:hover {
    background: linear-gradient(180deg, #48484d 0%, #2f2f33 100%) !important;
}
div.stButton > button:active {
    transform: translateY(2px) !important;
    box-shadow: 0 1px 0 #121214, 0 2px 3px rgba(0, 0, 0, 0.3) !important;
}

/* 3D লাল বাটন */
div.stButton > button[kind="primary"] {
    background: linear-gradient(180deg, #ef5350 0%, #c62828 100%) !important;
    color: #ffffff !important;
    border: 1px solid #8e0000 !important;
    box-shadow: 0 3px 0 #7f0000, 0 5px 6px rgba(0, 0, 0, 0.35), inset 0 1px 1px rgba(255, 255, 255, 0.35) !important;
}
div.stButton > button[kind="primary"]:hover {
    background: linear-gradient(180deg, #f44336 0%, #d32f2f 100%) !important;
}
div.stButton > button[kind="primary"]:active {
    transform: translateY(2px) !important;
    box-shadow: 0 1px 0 #7f0000, 0 2px 3px rgba(0, 0, 0, 0.3) !important;
}

/* মোবাইল স্ক্রিনের জন্য বিশেষ অ্যাডজাস্টমেন্ট (600px এর নিচে) */
@media (max-width: 600px) {
    .block-container {
        max-width: 100% !important;
        padding-top: 0.5rem !important;
        padding-left: 0.4rem !important;
        padding-right: 0.4rem !important;
    }
    [data-testid="stHorizontalBlock"] {
        gap: 4px !important;
        margin-bottom: -10px !important;
    }
    .calc-title {
        font-size: 17px !important;
        margin-bottom: 6px !important;
    }
    .calc-body-top {
        padding: 9px !important;
        margin-bottom: 8px !important;
        border-radius: 12px !important;
    }
    .recessed-screen {
        padding: 6px 10px !important;
    }
    .main-digits {
        font-size: 26px !important;
    }
    div.stButton > button {
        height: 34px !important;
        min-height: 34px !important;
        border-radius: 6px !important;
        box-shadow: 0 2px 0 #121214, 0 3px 4px rgba(0, 0, 0, 0.3) !important;
    }
    div.stButton > button p {
        font-size: 11.5px !important;
    }
    div.stButton > button[kind="primary"] {
        box-shadow: 0 2px 0 #7f0000, 0 3px 4px rgba(0, 0, 0, 0.3) !important;
    }
}

.bottom-hist {
    text-align: right;
    font-size: 12px;
    color: #666666;
    min-height: 18px;
    margin-top: 12px;
    font-family: 'Segoe UI', Arial, sans-serif;
}
</style>
""", unsafe_allow_html=True)

def evaluate_expr(expression, mode, last_ans):
    try:
        s = expression.replace("×", "*").replace("÷", "/").replace("^", "**")
        
        open_parens = s.count("(") - s.count(")")
        if open_parens > 0:
            s += ")" * open_parens

        s = re.sub(r'(\d|\)|π|Ans)\s*(?=\(|π|Ans|sin|cos|tan|asin|acos|atan|ln|log|sqrt|cbrt|\be\b)', r'\1*', s)
        s = re.sub(r'(\)|π|Ans|\be\b)\s*(?=\d)', r'\1*', s)

        s = s.replace("π", f"({math.pi})").replace("Ans", f"({last_ans})")
        s = re.sub(r'\be\b', f"({math.e})", s)
        s = re.sub(r'(\d+(\.\d+)?)%', r'(\1/100)', s)
        s = re.sub(r'(\d+)!', r'math.factorial(\1)', s)

        def sin_fn(x): return math.sin(math.radians(x)) if mode == "Deg" else math.sin(x)
        def cos_fn(x): return math.cos(math.radians(x)) if mode == "Deg" else math.cos(x)
        def tan_fn(x):
            if mode == "Deg" and (x % 180 == 90):
                raise ValueError("Undefined")
            return math.tan(math.radians(x)) if mode == "Deg" else math.tan(x)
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
        if isinstance(res, float):
            if math.isnan(res) or math.isinf(res):
                return "Error"
            if res.is_integer():
                return str(int(res))
            return str(round(res, 10))
        return str(res)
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
        st.session_state.expr += "×10^"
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

st.markdown('<div class="calc-title">🧮 Shajal Scientific Calculator</div>', unsafe_allow_html=True)

mem_flag = " | M" if st.session_state.memory != 0 else ""
badge_text = f"SCIENTIFIC | {st.session_state.angle_mode.upper()}{mem_flag}"

st.markdown(f"""
<div class="calc-body-top">
    <div class="recessed-screen">
        <div class="screen-header">
            <span class="status-badge">{badge_text}</span>
            <span class="top-line">{st.session_state.top_expr}</span>
        </div>
        <div class="main-digits">{st.session_state.display_val}</div>
    </div>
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

red_buttons = {"7", "8", "9", "4", "5", "6", "1", "2", "3", "0", ".", "AC", "="}

for r_i, row in enumerate(grid):
    cols = st.columns(5)
    for c_i, label in enumerate(row):
        b_type = "primary" if label in red_buttons else "secondary"
        if cols[c_i].button(label, key=f"g_{r_i}_{c_i}", type=b_type, use_container_width=True):
            press_btn(label)
            st.rerun()

# নিচের হিসাবের লাইন
st.markdown(f'<div class="bottom-hist">{st.session_state.last_history}</div>', unsafe_allow_html=True)
