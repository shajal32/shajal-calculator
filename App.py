import streamlit as st

st.title("Shajal's Web Calculator")

num1 = st.number_input("Enter first number:", value=0.0)
num2 = st.number_input("Enter second number:", value=0.0)
op = st.selectbox("Choose operation:", ["Add (+)", "Subtract (-)", "Multiply (*)", "Divide (/)"])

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
