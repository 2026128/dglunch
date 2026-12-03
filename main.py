
import streamlit as st

# ---------------------------------
# 1. 페이지 기본 설정
# ---------------------------------
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# ---------------------------------
# 2. 앱 제목과 안내 문구
# ---------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")
st.write("오늘 가장 맛있는 메뉴에 하트를 보내 주세요! 💕")

st.divider()

# ---------------------------------
# 3. 급식 메뉴 목록
# ---------------------------------
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# ---------------------------------
# 4. 메뉴별 하트 수 초기화
# ---------------------------------
# 처음 앱을 실행할 때 메뉴별 하트 수를 0으로 설정합니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# ---------------------------------
# 5. 메뉴와 하트 버튼 보여 주기
# ---------------------------------
for menu in menus:

    # 메뉴 이름과 버튼을 가로로 배치합니다.
    col1, col2 = st.columns([4, 1])

    with col1:
        st.write(f"🍽️ {menu}")

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트 수가 1 증가합니다.
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"heart_{menu}",
            use_container_width=True
        ):
            st.session_state.hearts[menu] += 1

            # 변경된 하트 수를 화면에 바로 반영합니다.
            st.rerun()

st.divider()

# ---------------------------------
# 6. 하트 투표 결과 보여 주기
# ---------------------------------
st.subheader("💖 현재 하트 현황")

for menu in menus:
    count = st.session_state.hearts[menu]
    st.write(f"❤️ {menu} : {count}개")

# ---------------------------------
# 7. 가장 인기 있는 메뉴 보여 주기
# ---------------------------------
max_hearts = max(st.session_state.hearts.values())

if max_hearts > 0:
    popular_menus = [
        menu for menu in menus
        if st.session_state.hearts[menu] == max_hearts
    ]

    st.success(
        f"🏆 현재 인기 메뉴: {', '.join(popular_menus)} "
        f"({max_hearts}개)"
    )
else:
    st.info("아직 하트를 받은 메뉴가 없어요. 첫 번째 하트를 보내 주세요! 💗")
