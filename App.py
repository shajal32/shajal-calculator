import streamlit as st
import math

st.title("Shajal's Scientific Calculator")

op = st.selectbox("Choose operation:", [
    "Add (+)",
    "Subtract (-)",
    "Multiply (*)",
    "Divide (/)",
    "Percentage (%)",
    "Power (x^y)",
    "Square (x²)",
    "Square Root (√x)",
    "Sin (sin x)",
    "Cos (cos x)",
    "Tan (tan x)",
    "Log (log10 x)"
])

single_input_ops = ["Square (x²)", "Square Root (√x)", "Sin (sin x)", "Cos (cos x)", "Tan (tan x)", "Log (log10 x)"]

if op in single_input_ops:
    num1 = st.number_input("Enter number (or angle in degrees):", value=0.0)
else:
    num1 = st.number_input("Enter first number:", value=0.0)
    num2 = st.number_input("Enter second number:", value=0.0)

if st.button("Calculate"):
    if op == "Add (+)":
        st.success(f"Result: {num1 + num2}")
    elif op == "Subtract (-)":
        st.success(f"Result: {num1 - num2}")
    elif op == "Multiply (*)":
        st.success(f"Result: {num1 * num2}")
    elif op == "Divide (/)":
        if num2 != 0:
            st.success(f"Result: {num1 / num2}")
        else:
            st.error("Cannot divide by zero!")
    elif op == "Percentage (%)":
        st.success(f"Result: {(num1 * num2) / 100}")
    elif op == "Power (x^y)":
        st.success(f"Result: {num1 ** num2}")
    elif op == "Square (x²)":
        st.success(f"Result: {num1 ** 2}")
    elif op == "Square Root (√x)":
        if num1 >= 0:
            st.success(f"Result: {math.sqrt(num1)}")
        else:
            st.error("Cannot find square root of a negative number!")
    elif op == "Sin (sin x)":
        st.success(f"Result: {math.sin(math.radians(num1))}")
    elif op == "Cos (cos x)":
        st.success(f"Result: {math.cos(math.radians(num1))}")
    elif op == "Tan (tan x)":
        st.success(f"Result: {math.tan(math.radians(num1))}")
    elif op == "Log (log10 x)":
        if num1 > 0:
            st.success(f"Result: {math.log10(num1)}")
        else:
            st.error("Number must be greater than 0!")
