import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="EC2 Streamlit 배포 과제",
    page_icon="🚀",
    layout="centered"
)

st.title("🚀 EC2 Streamlit 배포 과제")
st.write("AWS Learner Lab의 EC2 환경에서 실행 중인 Streamlit 앱입니다.")

st.divider()

st.subheader("간단한 입력 테스트")

name = st.text_input("이름을 입력하세요")
message = st.text_area("메시지를 입력하세요")

if st.button("결과 확인하기"):
    if name:
        st.success(f"{name}님, Streamlit 앱이 정상적으로 실행되고 있습니다!")
    else:
        st.warning("이름을 입력해주세요.")

    if message:
        st.info(f"입력한 메시지: {message}")

st.divider()

st.subheader("배포 확인 정보")
st.write("이 앱은 EC2 서버에서 실행되고, 외부 브라우저에서 접속할 수 있어야 합니다.")
st.write("현재 시간:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

st.caption("과제용 Streamlit 기본 앱")