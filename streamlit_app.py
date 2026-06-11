import streamlit as st

st.set_page_config(page_title="BMI 계산기", page_icon="⚖️", layout="centered")
st.title("⚖️ BMI 계산기")

col1, col2 = st.columns(2)
with col1:
    height_cm = st.number_input("키 (cm)", min_value=100.0, max_value=250.0, value=170.0, step=0.1)
with col2:
    weight = st.number_input("몸무게 (kg)", min_value=10.0, max_value=200.0, value=65.0, step=0.1)

if st.button("BMI 계산하기", type="primary"):
    bmi = weight / ((height_cm / 100) ** 2)
    st.subheader(f"당신의 BMI 지수는 **{bmi:.2f}** 입니다.")
    
    if bmi < 18.5:
        st.info("판정 결과: **저체중** 🍏")
    elif bmi < 23:
        st.success("판정 결과: **정상 체중** 🎉")
    elif bmi < 25:
        st.warning("판정 결과: **과체중** ⚠️")
    elif bmi < 30:
        st.error("판정 결과: **1단계 비만 (경도 비만)** 🏃‍♂️")
    elif bmi < 35:
        st.error("판정 결과: **2단계 비만 (중등도 비만)** 🩺")
    else:
        st.error("판정 결과: **3단계 비만 (고도 비만)** 🚨")