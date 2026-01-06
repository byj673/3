import streamlit as st
import random
import time

# 제목
st.title("정사각형 클릭 게임")

# 설명
st.write("정사각형을 클릭하면 다른 위치에 새로운 정사각형이 소환됩니다!")

# 세션 상태 초기화
if "square_position" not in st.session_state:
    st.session_state.square_position = (random.randint(0, 800), random.randint(0, 500))  # 처음 정사각형 위치 설정

# 정사각형 클릭 후 새 위치 설정
def generate_square():
    return (random.randint(0, 800), random.randint(0, 500))

# 클릭한 후 위치를 업데이트하는 함수
def on_square_click():
    st.session_state.square_position = generate_square()  # 새로운 위치로 업데이트

# 정사각형 표시
st.markdown(
    f"""
    <div style="position: absolute; left: {st.session_state.square_position[0]}px; top: {st.session_state.square_position[1]}px; 
    width: 100px; height: 100px; background-color: #3498db; cursor: pointer; border-radius: 10px;" 
    onclick="window.location.reload();"></div>
    """,
    unsafe_allow_html=True,
)

# 클릭 후 새 정사각형 나타나기
if st.button("정사각형 클릭!"):
    on_square_click()
    time.sleep(0.5)  # 잠시 대기 후 화면 새로 고침
