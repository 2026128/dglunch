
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
# 2. 앱 제목
# ---------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")
st.write("오늘 가장 좋아하는 메뉴에 마음껏 하트를 보내 주세요!")
st.caption("❤️ 하트는 여러 번 누를 수 있어요! 잘못 눌렀다면 취소 버튼을 눌러 주세요.")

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
# 4. 하트 개수 초기화
# ---------------------------------
# 각 메뉴의 하트 개수를 저장합니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# ---------------------------------
# 5. 인기 순서대로 메뉴 정렬
# ---------------------------------
sorted_menus = sorted(
    menus,
    key=lambda menu: -st.session_state.hearts[menu]
)

# ---------------------------------
# 6. 급식 메뉴와 버튼 표시
# ---------------------------------
st.subheader("🍽️ 오늘의 점심 메뉴")

for menu in sorted_menus:

    # 메뉴, 하트 버튼, 취소 버튼을 가로로 배치합니다.
    col1, col2, col3 = st.columns([3, 1, 1])

    # 메뉴 이름
    with col1:
        st.write(f"🍽️ **{menu}**")

    # 하트 추가 버튼
    with col2:
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"add_{menu}",
            use_container_width=True
        ):
            # 하트를 누를 때마다 1개씩 추가합니다.
            st.session_state.hearts[menu] += 1
            st.rerun()

    # 하트 취소 버튼
    with col3:
        if st.button(
            "↩️ 취소",
            key=f"cancel_{menu}",
            disabled=st.session_state.hearts[menu] == 0,
            use_container_width=True
        ):
            # 하트를 1개 줄입니다.
            st.session_state.hearts[menu] -= 1
            st.rerun()

st.divider()

# ---------------------------------
# 7. 인기 메뉴 TOP 3
# ---------------------------------
st.subheader("🏆 실시간 인기 메뉴 TOP 3")

ranking = sorted(
    menus,
    key=lambda menu: -st.session_state.hearts[menu]
)

# 하트가 1개 이상인 메뉴만 표시합니다.
voted_menus = [
    menu for menu in ranking
    if st.session_state.hearts[menu] > 0
]

if voted_menus:

    for index, menu in enumerate(voted_menus[:3]):
        count = st.session_state.hearts[menu]

        if index == 0:
            st.success(f"🥇 1위 {menu} ❤️ {count}개")

        elif index == 1:
            st.info(f"🥈 2위 {menu} ❤️ {count}개")

        else:
            st.write(f"🥉 3위 {menu} ❤️ {count}개")

else:
    st.info("아직 하트가 없어요! 첫 번째 하트를 보내 주세요 💗")

st.divider()

# ---------------------------------
# 8. 전체 하트 현황
# ---------------------------------
st.subheader("📊 전체 하트 현황")

for menu in ranking:
    count = st.session_state.hearts[menu]
    st.write(f"❤️ {menu}: {count}개")

# ---------------------------------
# 9. 마무리 안내
# ---------------------------------
st.divider()
st.caption("💗 마음에 드는 메뉴에 하트를 마음껏 보내 주세요!")
st.caption("↩️ 잘못 누른 하트는 취소 버튼으로 하나씩 줄일 수 있어요.")

