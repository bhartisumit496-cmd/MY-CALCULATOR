import streamlit as st

st.set_page_config(
    page_title="My Calculator",
    page_icon="🧮"
)

st.title("🧮 Simple Calculator")
st.write("Welcome to My Python Calculator")

# User Input
num1 = st.number_input("Enter First Number")
num2 = st.number_input("Enter Second Number")

# Operation
operation = st.selectbox(
    "Select Operation",
    ["Addition (+)", "Subtraction (-)", "Multiplication (*)", "Division (/)"]
)

# Calculate Button
if st.button("Calculate"):

    if operation == "Addition (+)":
        result = num1 + num2

    elif operation == "Subtraction (-)":
        result = num1 - num2

    elif operation == "Multiplication (*)":
        result = num1 * num2

    elif operation == "Division (/)":
        if num2 != 0:
            result = num1 / num2
        else:
            st.error("Cannot divide by zero!")
            result = None

    if result is not None:
        st.success(f"Result: {result}")