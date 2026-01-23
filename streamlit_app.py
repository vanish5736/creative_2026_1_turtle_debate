import streamlit as st

st.title("💬 거북이 학습그룹 토론")
st.write("💡팀 활동과 관련하여 아래의 주제 중 한 가지를 골라 팀원들과 토론해 보세요.")
st.divider()
st.success("✅ 아래에서 우리 팀을 먼저 선택하세요.")
team = st.selectbox("팀 선택",["거북이거북", "북북이", "기룡이"])