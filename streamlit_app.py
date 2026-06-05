import sys
import streamlit as st

st.title("🍿 팝콘 세트 메뉴")

# 기존 코드를 텍스트박스로 화면에 그대로 보여주기
with st.echo():
    # ---- 여기서부터 기존 코드 100% 동일 ----
    popcorn_options = ["기본", "카라멜", "어니언"]
    drink_options = ["생수", "탄산음료"]

    for popcorn in popcorn_options:
        for drink in drink_options:
            # print() 함수가 콘솔이 아니라 스트림릿 화면에 바로 찍히도록 설정
            st.write(f"세트메뉴: {popcorn} 팝콘, {drink}")