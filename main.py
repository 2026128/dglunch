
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
st.caption("❤️ 하트 추가 | ↩️ 하트 취소")

st.divider()

# ---------------------------------
# 3. 급식 메뉴 목록
# ---------------------------------
# 메뉴 순서는 절대 바뀌지 않습니다.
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
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# ---------------------------------
# 5. 인기 순위 계산
# ---------------------------------
# 하트가 많은 순서로 순위를 계산합니다.
ranking = sorted(
    menus,
    key=lambda menu: -st.session_state.hearts[menu]
)

# 메뉴별 순위를 저장합니다.
# 하트가 0개인 메뉴는 순위를 표시하지 않습니다.
rank_numbers = {}

for index, menu in enumerate(ranking):
    if st.session_state.hearts[menu] > 0:
        rank_numbers[menu] = index + 1

# ---------------------------------
# 6. 급식 메뉴 표시
# ---------------------------------
st.subheader("🍽️ 오늘의 점심 메뉴")

# 원래 메뉴 순서대로 화면에 표시합니다.
for menu in menus:

    col1, col2, col3 = st.columns([3.5, 1.2, 1.2])

    # 메뉴 이름과 인기 순위
    with col1:

        if menu in rank_numbers:
            rank = rank_numbers[menu]

            if rank == 1:
                rank_text = "🥇 1등"
            elif rank == 2:
                rank_text = "🥈 2등"
            elif rank == 3:
                rank_text = "🥉 3등"
            else:
                rank_text = f"{rank}등"

            st.write(f"🍽️ **{menu}** {rank_text}")

        else:
            st.write(f"🍽️ **{menu}**")

    # 하트 추가 버튼
    with col2:
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"add_{menu}",
            use_container_width=True
        ):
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
            st.session_state.hearts[menu] -= 1
            st.rerun()

st.divider()

# ---------------------------------
# 7. 실시간 인기 메뉴 TOP 3
# ---------------------------------
st.subheader("🏆 실시간 인기 메뉴 TOP 3")

# 하트가 1개 이상인 메뉴만 인기 순위에 표시합니다.
voted_menus = [
    menu for menu in ranking
    if st.session_state.hearts[menu] > 0
]

if voted_menus:

    for index, menu in enumerate(voted_menus[:3]):

        count = st.session_state.hearts[menu]

        if index == 0:
            st.success(f"🥇 1등 {menu} ❤️ {count}개")

        elif index == 1:
            st.info(f"🥈 2등 {menu} ❤️ {count}개")

        else:
            st.write(f"🥉 3등 {menu} ❤️ {count}개")

else:
    st.info("아직 하트가 없어요! 첫 번째 하트를 보내 주세요 💗")

st.divider()

# ---------------------------------
# 8. 전체 하트 현황
# ---------------------------------
st.subheader("📊 전체 하트 현황")

for menu in menus:
    st.write(
        f"❤️ {menu}: {st.session_state.hearts[menu]}개"
    )

# ---------------------------------
# 9. 마무리 안내
# ---------------------------------
st.divider()
st.caption("💗 메뉴 위치는 그대로! 인기 순위만 실시간으로 변경됩니다.")
st.caption("❤️ 하트는 여러 번 누를 수 있고 취소 버튼으로 줄일 수 있어요.")

