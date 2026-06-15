import streamlit as st

st.title("🎮 캐릭터 선택 및 능력치 조회 (추천)")

characters = ["전사", "마법사", "궁수"]
power = [99, 54, 79]

# 입력값 (Input): 글자로 바로 고르는 st.selectbox 사용
selected_name = st.selectbox("캐릭터를 고르세요:", characters)

# 선택한 캐릭터가 몇 번째 인덱스인지 계산 (1을 더해 원본의 choice 번호와 매핑)
choice = characters.index(selected_name) + 1

st.divider()

# 출력값 (Output): 핵심 로직 조건문 그대로 유지
st.subheader("🔍 선택 결과")

if choice == 1:
    st.success(f"선택한 캐릭터: {characters[0]}")
    st.info(f"공격력: {power[0]}")
    
if choice == 2:
    st.success(f"선택한 캐릭터: {characters[1]}")
    st.info(f"공격력: {power[1]}")
    
if choice == 3:
    st.success(f"선택한 캐릭터: {characters[2]}")
    st.info(f"공격력: {power[2]}")