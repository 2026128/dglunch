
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
st.write("오늘 가장 맛있는 메뉴에 하트를 보내 주세요!")
st.caption("❤️ 하트를 누르면 투표하고, 한 번 더 누르면 취소할 수 있어요.")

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
# 4. 하트 투표 데이터 초기화
# ---------------------------------
# 각 메뉴의 하트 수를 저장합니다.
if "hearts" not in st.session_state:
    st.session_state.hearts = {
        menu: 0 for menu in menus
    }

# 각 메뉴에 내가 하트를 눌렀는지 저장합니다.
if "my_votes" not in st.session_state:
    st.session_state.my_votes = {
        menu: False for menu in menus
    }

# ---------------------------------
# 5. 현재 인기 순서대로 메뉴 정렬
# ---------------------------------
# 하트가 많은 메뉴가 위로 올라갑니다.
# 하트 수가 같으면 기존 메뉴 순서를 유지합니다.
sorted_menus = sorted(
    menus,
    key=lambda menu: -st.session_state.hearts[menu]
)

# ---------------------------------
# 6. 메뉴와 하트 버튼 표시
# ---------------------------------
st.subheader("🍽️ 오늘의 점심 메뉴")

for index, menu in enumerate(sorted_menus):

    # 메뉴와 하트 버튼을 가로로 배치합니다.
    col1, col2 = st.columns([4, 1])

    # 순위 표시
    with col1:
        if index == 0 and st.session_state.hearts[menu] > 0:
            rank = "🥇"
        elif index == 1 and st.session_state.hearts[menu] > 0:
            rank = "🥈"
        elif index == 2 and st.session_state.hearts[menu] > 0:
            rank = "🥉"
        else:
            rank = "🍽️"

        st.write(f"**{rank} {menu}**")

    # 하트 버튼 표시
    with col2:

        # 이미 하트를 눌렀다면 취소 버튼처럼 표시합니다.
        if st.session_state.my_votes[menu]:
            button_text = f"💔 {st.session_state.hearts[menu]}"
        else:
            button_text = f"❤️ {st.session_state.hearts[menu]}"

        if st.button(
            button_text,
            key=f"heart_{menu}",
            use_container_width=True
        ):

            # 이미 투표했다면 취소합니다.
            if st.session_state.my_votes[menu]:
                st.session_state.hearts[menu] -= 1
                st.session_state.my_votes[menu] = False

            # 투표하지 않았다면 하트를 추가합니다.
            else:
                st.session_state.hearts[menu] += 1
                st.session_state.my_votes[menu] = True

            # 변경된 투표 결과를 바로 반영합니다.
            st.rerun()

st.divider()

# ---------------------------------
# 7. 실시간 인기 메뉴 순위
# ---------------------------------
st.subheader("🏆 실시간 인기 메뉴 TOP 3")

# 하트 수가 많은 순서로 다시 정렬합니다.
ranking = sorted(
    menus,
    key=lambda menu: -st.session_state.hearts[menu]
)

# 하트가 있는 메뉴만 인기 순위에 표시합니다.
voted_menus = [
    menu for menu in ranking
    if st.session_state.hearts[menu] > 0
]

if voted_menus:

    for index, menu in enumerate(voted_menus[:3]):
        count = st.session_state.hearts[menu]

        if index == 0:
            st.success(f"🥇 1위  {menu} ❤️ {count}개")
        elif index == 1:
            st.info(f"🥈 2위  {menu} ❤️ {count}개")
        else:
            st.write(f"🥉 3위  {menu} ❤️ {count}개")

else:
    st.info("아직 투표가 없어요. 가장 좋아하는 메뉴에 하트를 보내 주세요! 💗")

st.divider()

# ---------------------------------
# 8. 전체 투표 현황
# ---------------------------------
st.subheader("📊 전체 하트 현황")

for menu in ranking:
    count = st.session_state.hearts[menu]

    st.write(f"❤️ {menu}: {count}개")

st.caption("※ 하트를 다시 누르면 투표가 취소됩니다.")
