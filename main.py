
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
# 3. 급식 메뉴와 사진 주소
# ---------------------------------
# 메뉴 이름과 해당 메뉴의 사진 주소를 저장합니다.
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}

# 메뉴 순서는 이 목록에 적힌 순서로 고정됩니다.
menus = list(menu_images.keys())

# ---------------------------------
# 4. 하트 개수 초기화
# ---------------------------------
# 처음 접속했을 때 모든 메뉴의 하트를 0으로 설정합니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# ---------------------------------
# 5. 인기 순위 계산
# ---------------------------------
# 하트가 많은 메뉴부터 순위를 계산합니다.
# 메뉴가 화면에 표시되는 순서는 변경하지 않습니다.
ranking = sorted(
    menus,
    key=lambda menu: -st.session_state.hearts[menu]
)

# 메뉴별 순위를 저장합니다.
rank_numbers = {}

for index, menu in enumerate(ranking):
    if st.session_state.hearts[menu] > 0:
        rank_numbers[menu] = index + 1

# ---------------------------------
# 6. 급식 메뉴와 사진 표시
# ---------------------------------
st.subheader("🍽️ 오늘의 점심 메뉴")

# 원래 메뉴 순서대로 화면에 표시합니다.
for menu in menus:

    # 사진, 메뉴 이름, 하트 버튼, 취소 버튼을 배치합니다.
    col1, col2, col3, col4 = st.columns(
        [1.2, 3.2, 1.2, 1.2],
        vertical_alignment="center"
    )

    # 메뉴 사진
    with col1:
        st.image(
            menu_images[menu],
            width=90
        )

    # 메뉴 이름과 인기 순위
    with col2:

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

            st.markdown(f"**{menu}**")
            st.caption(rank_text)

        else:
            st.markdown(f"**{menu}**")

    # 하트 추가 버튼
    with col3:
        if st.button(
            f"❤️ {st.session_state.hearts[menu]}",
            key=f"add_{menu}",
            use_container_width=True
        ):
            st.session_state.hearts[menu] += 1
            st.rerun()

    # 하트 취소 버튼
    with col4:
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

# 하트가 1개 이상인 메뉴만 표시합니다.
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

