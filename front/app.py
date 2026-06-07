import streamlit as st
import requests

st.set_page_config(
    page_title="마케터 직무 추천기",
    page_icon="📈"
)

st.title("📈 마케터 직무 추천기")
st.write("관심 분야와 성향을 입력하면 나에게 맞는 마케팅 직무를 추천해드립니다.")

interest = st.selectbox(
    "관심 분야를 선택하세요",
    ["데이터", "SNS", "광고", "고객관리"]
)

personality = st.text_input("성격을 입력하세요 (예: 분석적, 창의적, 외향적)")
work_style = st.text_input("선호 업무 방식을 입력하세요 (예: 꼼꼼, 도전)")

if st.button("추천받기"):

    with st.spinner("추천 분석 중..."):
        try:
            response = requests.post(
                "http://back:8000/recommend",
                json={
                    "interest": interest,
                    "personality": personality,
                    "work_style": work_style
                }
            )

            result = response.json()

            st.success(f"추천 직무: {result['job']}")
            st.subheader("직무 설명")
            st.write(result["description"])

        except Exception as e:
            st.error("백엔드 연결 실패 😢")
            st.write(e)