import streamlit as st             #설치했는데도 오류가 나면 - pip install --upgrade streamlit
import numpy as np
import pandas as pd                # 액셀자료 다룰때 pandas 많이 씀
from datetime import datetime as dt 
import datetime 


st.title("이것이 타이틀이다")         # 런하는 방법 - streamlit run streamlit.py
st.header("이것이 헤더이다")
st.subheader("이것이 서브헤더이다")
st.text("이것이 텍스트이다.")


st.title("스마일 : ㅎㅎ")
st.caption("캡션을 한번 넣어봤습니다")
st.markdown("**굵게** *기울임* ~~취소선~~")
st.markdown("**김소원** *김소원* ~김소원~")


# 코드 표시
sample_code = '''
def hello():
    print("Hello, Streamlit!")
'''

st.code(sample_code, language='python')



# 마크다운 문법 지원 - 색상 변경, 볼드체, 기울기 등등
st.markdown("텍스트의 색상을 :green[초록색]으로, 그리고 **:blue[파란색]** 볼드체를 설정할 수 있다")
st.markdown(":green[$\sqrt{x^2 + y^2} = 1$] 와 같은 수식도 지원한다")
st.latex(r'\sqrt{x^2 + y^2} = 1')




st.title("데이터프레임 출력하기")
# datafreame 생성
datafreame = pd.DataFrame({
    "first column" : [1, 2, 3, 4],
    "second column" : [10, 20, 30, 40]
})

# datafreame -  표 생성
st.dataframe(datafreame)  

# 테이블 출력   - 위의 datafreme과 차이점 : freame은 표 움직임, 오름차순 설정 가능 / 테이블은 고정된 것
st.table(datafreame)

# 메트릭 - 통계치 출력
st.metric(label="온도", value="25 ℃", delta="1.2 ℃")
st.metric(label="삼성전자", value="140,000원", delta="+3,800원")

# 컬럼으로 영역 나누어 표기
col1, col2, col3 = st.columns(3)
col1.metric(label="달러USD", value="1,471원", delta="+30원")
col2.metric(label="유로EUR", value="1,590원", delta="+20원")
col3.metric(label="엔JPY", value="1,100원", delta="-5원")

# 버튼 클릭
button = st.button("버튼을 눌러주세요")
if button:
    st.write(":blue[버튼]이 눌렸습니다!")

# 체크박스
agree = st.checkbox("동의하십니까?")
if agree:
    st.write("동의하셨습니다.")

# 라디오 버튼  - 동그라미 체크박스 (성별 등)
mbti = st.radio(
    "당신의 MBTI는 무엇인가요?", 
    ("INTJ", "INTP", "ENTJ", "ENFP"),
    index=2)                                   # 어떤걸 첫번째로 체크하고 시작할 것인지

if mbti == "INTJ":
    st.write("당신은 전략가형입니다!")
elif mbti == "INTP":
    st.write("당신은 논리형입니다!")
elif mbti == "ENTJ":
    st.write("당신은 지도자형입니다!")  
else:
    st.write("당신은 활동가형입니다!")


# 셀렉트박스
favorite_color = st.selectbox(
    "당신이 좋아하는 과일은 무엇인가요?",
    ("사과", "바나나", "체리", "포도"))
st.write(f"당신이 좋아하는 색깔은 :red[{favorite_color}]입니다!")

# 멀티셀렉트박스
hobbies = st.multiselect(
    "당신의 취미는 무엇인가요?",
    ["독서", "여행", "운동", "게임", "요리"])
st.write("당신의 취미는 :green[{}]입니다!".format(", ".join(hobbies)))




# 슬라이더
age = st.slider(
    "당신의 나이는 몇 살인가요?",
    0, 120, 25)                               # 최소, 최대, 기본값

st.write(f"당신의 나이는 :blue[{age}]살 입니다!")

value = st.slider(
    "범위의 값을 다음과 같은 범위로 설정하세요",
    0.0, 100.0, (25.0, 75.0))
st.write(f"당신이 선택한 범위는 :red[{value}]입니다!")


# 날짜 선택 - 슬라이더
start_time = st.slider(
    "언제 약속을 잡는 것이 좋을까요?",
    min_value = dt(2026, 1, 1, 0, 0),
    max_value = dt(2026, 1, 31, 0, 0),
    value = dt(2026, 1, 15, 0, 0),
    step = datetime.timedelta(days=1),
    format="YYYY-MM-DD"
)

st.write(f"당신이 선택한 약속 날짜는 :green[{start_time}]입니다!")



# 텍스트 입력
title = st.text_input(
    label="가고 싶은 여행지가 있나요?",
    placeholder="예: 제주도, 뉴질랜드, 캐나다"
    )
st.write(f"당신이 가고 싶은 여행지는 :blue[{title}]입니다!")


# 숫자 입력
number = st.number_input(
    label="몇 개의 사과를 구매하시겠습니까?",
    min_value=0,
    max_value=100,
    value=5,
    step=1
)
st.write(f"사과를 :red[{number}]개 구매하셨습니다!")

# 파일 다운로드 버튼
st.download_button(
    label="CSV 다운로드",
    data=datafreame.to_csv(index=False).encode('utf-8'),
    file_name="sample.csv",
    mime="text/csv"
)