import streamlit as st

st.set_page_config(page_title="재활용 지도 앱", page_icon="🌍", layout="wide")
st.title("♻️ 2023년 분리배출량 지도 보기")

st.write("아래 버튼을 눌러 2023년 분리배출량 지도를 확인하세요:")

# ✅ 지도 링크 버튼
st.markdown(
    '[🗺️ 2023년 지도 보기](https://cow64happy.github.io/recycle-map-app/recycling_map_2023.html)',
    unsafe_allow_html=True
)

