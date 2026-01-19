# app_simple.py - Everything in one file
import streamlit as st

# Calculator functions
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

# Streamlit app
st.title("Simple Calculator")

# Input numbers
num1 = st.number_input("First number", value=10.0)
num2 = st.number_input("Second number", value=5.0)

# Operation selection
operation = st.selectbox(
    "Select operation",
    ["+", "-", "x", "÷"]
)

# Calculate
if operation == "+":
    result = add(num1, num2)
elif operation == "-":
    result = subtract(num1, num2)
elif operation == "x":
    result = multiply(num1, num2)
elif operation == "÷":
    result = divide(num1, num2)

# Show result
st.write("---")
st.subheader("Result")

if isinstance(result, str) and "Error" in result:
    st.error(result)
else:
    st.success(f"{num1} {operation} {num2} = {result}")