import streamlit as st
import random
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(page_title="오늘의 인사", page_icon="🌿", layout="centered")

now = datetime.now(ZoneInfo("Asia/Seoul"))
weekday = "월화수목금토일"[now.weekday()]
greetings = [
    "좋은 아침입니다. 오늘도 안전하게 시작하세요.",
    "오늘도 수고 많으십니다.",
    "컨디션 관리 잘 하시고, 좋은 하루 되세요.",
    "차분하게 한 걸음씩 가겠습니다.",
    "오늘 하루도 좋은 기운으로 시작합니다.",
]
greeting = random.Random(now.date().isoformat()).choice(greetings)

st.title(f"{now.year}년 {now.month}월 {now.day}일 ({weekday})")
st.subheader(greeting)