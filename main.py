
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
# 2. 따뜻한 급식실 배경 디자인
# ---------------------------------
st.markdown("""
<style>
/* 전체 배경을 따뜻한 크림색으로 설정 */
.stApp {
    background: linear-gradient(
        135deg,
        #FFF8ED 0%,
        #FFF1E3 50%,
        #FCE8D8 100%
    );
}

/* 본문 너비와 여백 */
.block-container {
    max-width: 900px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* 제목 색상 */
h1, h2, h3 {
    color: #80543C !important;
}

/* 일반 글씨 색상 */
.stMarkdown p {
    color: #654B3B;
}

/* 버튼 디자인 */
.stButton button {
    border-radius: 14px;
    border: 1px solid #E8D1BD;
    background-color: #FFFCF7;
    color: #80543C;
    font-weight: bold;
    transition: 0.2s;
}

/* 버튼에 마우스를 올렸을 때 */
.stButton button:hover {
    border-color: #D69A72;
    background-color: #FFF0E2;
    color: #A45D3C;
}

/* 구분선 */
hr {
    border-color: #EBD9C8;
}

/* 안내 상자 */
[data-testid="stAlert"] {
    border-radius: 14px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------------
# 3. 앱 제목
# ---------------------------------
st.title("💗 두근두근 급식실")
st.subheader("🍚 12월 3일(목) 점심 메뉴")

st.markdown(
    "오늘의 급식 메뉴를 평가해 주세요! 🧡"
)
st.caption(
    "❤️ 좋아요는 +1점 | 👎 싫어요는 -1점 | ↩️ 취소는 각각 따로 가능해요."
)

st.divider()

# ---------------------------------
# 4. 메뉴와 음식 사진 주소
# ---------------------------------
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
}

# 메뉴 순서는 처음 정한 그대로 유지합니다.
menus = list(menu_images.keys())

# ---------------------------------
# 5. 투표 데이터 초기화
# ---------------------------------
# 이전 버전의 하트 수가 있다면 좋아요로 가져옵니다.
if "likes" not in st.session_state:
    if "hearts" in st.session_state:
        st.session_state.likes = st.session_state.hearts.copy()
    else:
        st.session_state.likes = {
            menu: 0 for menu in menus
        }

# 싫어요 개수를 저장합니다.
if "dislikes" not in st.session_state:
    st.session_state.dislikes = {
        menu: 0 for menu in menus
    }

# ---------------------------------
# 6. 순점수 계산
# ---------------------------------
# 순점수 = 좋아요 - 싫어요
scores = {
    menu: (
        st.session_state.likes[menu]
        - st.session_state.dislikes[menu]
    )
    for menu in menus
}

# 순점수가 높은 순서로 순위를 계산합니다.
# 점수가 같으면 기존 메뉴 순서를 유지합니다.
ranking = sorted(
    menus,
    key=lambda menu: -scores[menu]
)

# 메뉴별 순위 저장
rank_numbers = {}

for index, menu in enumerate(ranking):
    rank_numbers[menu] = index + 1

# ---------------------------------
# 7. 급식 메뉴 표시
# ---------------------------------
st.subheader("🍽️ 오늘의 점심 메뉴")

for menu in menus:

    # 메뉴 사진과 이름을 표시합니다.
    with st.container(border=True):

        col1, col2 = st.columns(
            [1.2, 3.8],
            vertical_alignment="center"
        )

        # 음식 사진
        with col1:
            st.image(
                menu_images[menu],
                width=100
            )

        # 메뉴 이름과 순위
        with col2:

            rank = rank_numbers[menu]
            score = scores[menu]

            if rank == 1:
                rank_text = "🥇 1등"
            elif rank == 2:
                rank_text = "🥈 2등"
            elif rank == 3:
                rank_text = "🥉 3등"
            else:
                rank_text = f"{rank}등"

            st.markdown(f"### {menu}")
            st.markdown(f"**{rank_text}**")

            if score > 0:
                st.success(f"순점수 +{score}점")
            elif score < 0:
                st.error(f"순점수 {score}점")
            else:
                st.info("순점수 0점")

        # 좋아요와 싫어요 투표 버튼
        st.write("")

        col1, col2, col3, col4 = st.columns(
            [1.5, 0.8, 1.5, 0.8]
        )

        # 좋아요 버튼
        with col1:
            if st.button(
                f"❤️ 좋아요 {st.session_state.likes[menu]}",
                key=f"like_{menu}",
                use_container_width=True
            ):
                st.session_state.likes[menu] += 1
                st.rerun()

        # 좋아요 취소 버튼
        with col2:
            if st.button(
                "↩️",
                key=f"cancel_like_{menu}",
                disabled=st.session_state.likes[menu] == 0,
                help="좋아요 1개 취소",
                use_container_width=True
            ):
                st.session_state.likes[menu] -= 1
                st.rerun()

        # 싫어요 버튼
        with col3:
            if st.button(
                f"👎 싫어요 {st.session_state.dislikes[menu]}",
                key=f"dislike_{menu}",
                use_container_width=True
            ):
                st.session_state.dislikes[menu] += 1
                st.rerun()

        # 싫어요 취소 버튼
        with col4:
            if st.button(
                "↩️",
                key=f"cancel_dislike_{menu}",
                disabled=st.session_state.dislikes[menu] == 0,
                help="싫어요 1개 취소",
                use_container_width=True
            ):
                st.session_state.dislikes[menu] -= 1
                st.rerun()

# ---------------------------------
# 8. 실시간 인기 메뉴 TOP 3
# ---------------------------------
st.divider()
st.subheader("🏆 실시간 인기 메뉴 TOP 3")

# 순점수가 높은 메뉴부터 보여 줍니다.
top_menus = ranking[:3]

for index, menu in enumerate(top_menus):

    like_count = st.session_state.likes[menu]
    dislike_count = st.session_state.dislikes[menu]
    score = scores[menu]

    if index == 0:
        st.success(
            f"🥇 1등 {menu} | 순점수 {score:+d}점"
        )
    elif index == 1:
        st.info(
            f"🥈 2등 {menu} | 순점수 {score:+d}점"
        )
    else:
        st.write(
            f"🥉 3등 {menu} | 순점수 {score:+d}점"
        )

# ---------------------------------
# 9. 전체 투표 결과
# ---------------------------------
st.divider()
st.subheader("📊 전체 투표 현황")

for menu in menus:

    like_count = st.session_state.likes[menu]
    dislike_count = st.session_state.dislikes[menu]
    score = scores[menu]

    st.markdown(f"**🍽️ {menu}**")
    st.write(
        f"❤️ 좋아요 {like_count}개"
        f"　👎 싫어요 {dislike_count}개"
        f"　📊 순점수 {score:+d}점"
    )

# ---------------------------------
# 10. 마무리 안내
# ---------------------------------
st.divider()

st.markdown(
    """
    <div style="
        background-color: #FFF0E2;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        border: 1px solid #EBD3BE;
    ">
        <h3 style="color: #9A6545;">
            💗 두근두근 급식실 💗
        </h3>
        <p style="color: #80543C;">
            여러분의 솔직한 투표로 오늘의 인기 메뉴를 뽑아 주세요!
        </p>
        <p style="color: #A4775C;">
            ❤️ 좋아요 - 👎 싫어요 = 오늘의 순점수
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
