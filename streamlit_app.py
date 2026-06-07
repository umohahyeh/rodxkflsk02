import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import math

# 페이지 설정
st.set_page_config(
    page_title="일차함수 그래프 탐구",
    page_icon="📈",
    layout="wide"
)

# 세션 상태 초기화
if 'a' not in st.session_state:
    st.session_state.a = 1.0
if 'b' not in st.session_state:
    st.session_state.b = 0.0
if 'point1_x' not in st.session_state:
    st.session_state.point1_x = -2.0
if 'point1_y' not in st.session_state:
    st.session_state.point1_y = -2.0
if 'point2_x' not in st.session_state:
    st.session_state.point2_x = 2.0
if 'point2_y' not in st.session_state:
    st.session_state.point2_y = 2.0
if 'note' not in st.session_state:
    st.session_state.note = ""
if 'use_manual' not in st.session_state:
    st.session_state.use_manual = True

# 제목
st.title("📈 일차함수 그래프 탐구")
st.markdown("---")

# 메인 콘텐츠를 2개 컬럼으로 분할
col1, col2 = st.columns([1.5, 1])

with col1:
    st.subheader("📊 그래프 조작 영역")
    
    # 제어 방식 선택
    control_method = st.radio(
        "조절 방식을 선택하세요:",
        ["슬라이더 조절", "점 드래그로 조절"],
        horizontal=True
    )
    
    if control_method == "슬라이더 조절":
        st.session_state.use_manual = True
        # 기울기 조절
        col_a, col_b = st.columns(2)
        with col_a:
            st.session_state.a = st.slider(
                "기울기 (a)",
                min_value=-5.0,
                max_value=5.0,
                value=st.session_state.a,
                step=0.1,
                key="slider_a"
            )
        
        with col_b:
            st.session_state.b = st.slider(
                "절편 (b)",
                min_value=-10.0,
                max_value=10.0,
                value=st.session_state.b,
                step=0.1,
                key="slider_b"
            )
    
    else:  # 점 드래그로 조절
        st.session_state.use_manual = False
        st.info("💡 아래 점의 좌표를 조정하여 그래프를 변경해보세요!")
        
        col_p1, col_p2 = st.columns(2)
        with col_p1:
            st.write("**점 1 좌표**")
            st.session_state.point1_x = st.slider(
                "점 1 - X 좌표",
                min_value=-8.0,
                max_value=8.0,
                value=st.session_state.point1_x,
                step=0.1,
                key="p1_x"
            )
            st.session_state.point1_y = st.slider(
                "점 1 - Y 좌표",
                min_value=-8.0,
                max_value=8.0,
                value=st.session_state.point1_y,
                step=0.1,
                key="p1_y"
            )
        
        with col_p2:
            st.write("**점 2 좌표**")
            st.session_state.point2_x = st.slider(
                "점 2 - X 좌표",
                min_value=-8.0,
                max_value=8.0,
                value=st.session_state.point2_x,
                step=0.1,
                key="p2_x"
            )
            st.session_state.point2_y = st.slider(
                "점 2 - Y 좌표",
                min_value=-8.0,
                max_value=8.0,
                value=st.session_state.point2_y,
                step=0.1,
                key="p2_y"
            )
        
        # 두 점으로부터 기울기와 절편 계산
        if st.session_state.point1_x != st.session_state.point2_x:
            # 기울기: (y2 - y1) / (x2 - x1)
            st.session_state.a = (st.session_state.point2_y - st.session_state.point1_y) / \
                                  (st.session_state.point2_x - st.session_state.point1_x)
            # 절편: y = ax + b에서 b = y - ax
            st.session_state.b = st.session_state.point1_y - st.session_state.a * st.session_state.point1_x
        
        st.markdown("---")
    
    # 현재 함수식 표시
    st.markdown("### 📝 현재 함수식")
    
    # 함수식 포매팅
    a_val = st.session_state.a
    b_val = st.session_state.b
    
    if b_val >= 0:
        func_str = f"y = {a_val:.2f}x + {b_val:.2f}"
    else:
        func_str = f"y = {a_val:.2f}x - {abs(b_val):.2f}"
    
    st.info(f"### {func_str}")
    
    # 그래프 그리기
    st.markdown("### 📐 그래프")
    
    fig, ax = plt.subplots(figsize=(8, 8))
    
    # 배경 설정
    ax.set_facecolor('#f8f9fa')
    fig.patch.set_facecolor('white')
    
    # 축 범위 설정
    x_range = np.array([-8, 8])
    y_range = a_val * x_range + b_val
    
    # 격자 그리기
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    
    # 축 그리기
    ax.axhline(y=0, color='black', linewidth=0.8)
    ax.axvline(x=0, color='black', linewidth=0.8)
    
    # 그래프 그리기
    x = np.linspace(-8, 8, 200)
    y = a_val * x + b_val
    ax.plot(x, y, 'b-', linewidth=2.5, label=func_str)
    
    # 점 표시 (드래그 모드에서만)
    if not st.session_state.use_manual:
        ax.plot(st.session_state.point1_x, st.session_state.point1_y, 
                'ro', markersize=10, label='점 1', zorder=5)
        ax.plot(st.session_state.point2_x, st.session_state.point2_y, 
                'go', markersize=10, label='점 2', zorder=5)
        
        # 점의 좌표 표시
        ax.annotate(
            f'({st.session_state.point1_x:.1f}, {st.session_state.point1_y:.1f})',
            xy=(st.session_state.point1_x, st.session_state.point1_y),
            xytext=(5, 5),
            textcoords='offset points',
            fontsize=9,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7)
        )
        ax.annotate(
            f'({st.session_state.point2_x:.1f}, {st.session_state.point2_y:.1f})',
            xy=(st.session_state.point2_x, st.session_state.point2_y),
            xytext=(5, 5),
            textcoords='offset points',
            fontsize=9,
            bbox=dict(boxstyle='round,pad=0.3', facecolor='lightgreen', alpha=0.7)
        )
    
    # y절편 점 표시
    if -8 <= b_val <= 8:
        ax.plot(0, b_val, 'mo', markersize=8, label=f'y절편 (0, {b_val:.2f})', zorder=4)
    
    # x절편 계산 및 표시
    if a_val != 0:
        x_intercept = -b_val / a_val
        if -8 <= x_intercept <= 8:
            ax.plot(x_intercept, 0, 'co', markersize=8, label=f'x절편 ({x_intercept:.2f}, 0)', zorder=4)
    
    # 축 설정
    ax.set_xlim(-8, 8)
    ax.set_ylim(-8, 8)
    ax.set_xlabel('x', fontsize=12, fontweight='bold')
    ax.set_ylabel('y', fontsize=12, fontweight='bold')
    ax.set_aspect('equal')
    ax.legend(loc='upper left', fontsize=10)
    ax.set_title('좌표평면', fontsize=14, fontweight='bold', pad=20)
    
    # 그래프 출력
    st.pyplot(fig)
    plt.close(fig)

with col2:
    st.subheader("🔍 탐구 영역")
    
    # 기울기와 절편 정보
    st.markdown("#### 📌 함수의 특징")
    
    info_col1, info_col2 = st.columns(2)
    with info_col1:
        st.metric("기울기 (a)", f"{a_val:.2f}")
    with info_col2:
        st.metric("절편 (b)", f"{b_val:.2f}")
    
    # 기울기 해석
    st.markdown("#### 기울기의 의미")
    if a_val > 0:
        st.success("📈 **양의 기울기**: 그래프가 왼쪽 아래에서 오른쪽 위로 올라갑니다.")
    elif a_val < 0:
        st.warning("📉 **음의 기울기**: 그래프가 왼쪽 위에서 오른쪽 아래로 내려갑니다.")
    else:
        st.info("➡️ **기울기가 0**: 그래프가 수평선입니다.")
    
    # 절편 해석
    st.markdown("#### 절편의 의미")
    st.write(f"절편 **{b_val:.2f}**는 그래프가 y축과 만나는 점입니다.")
    if b_val > 0:
        st.write("👆 y축의 양수 부분에서 만납니다.")
    elif b_val < 0:
        st.write("👇 y축의 음수 부분에서 만납니다.")
    else:
        st.write("🎯 원점(0, 0)을 지납니다.")
    
    # 탐구 질문
    st.markdown("---")
    st.markdown("#### 🎓 탐구 질문")
    
    with st.expander("💬 기울기가 증가하면 그래프는 어떻게 변하는가?"):
        st.markdown("""
        **탐구 방법:**
        1. 기울기(a)를 천천히 증가시켜보세요.
        2. 그래프의 방향이 어떻게 변하는지 관찰하세요.
        
        **발견할 점:**
        - 기울기가 커질수록 그래프는 더 가파르게 올라갑니다.
        - 기울기가 1에서 5로 변할 때의 변화를 비교해보세요.
        """)
    
    with st.expander("➡️ 기울기가 음수이면 그래프는 어떤 방향으로 나타나는가?"):
        st.markdown("""
        **탐구 방법:**
        1. 기울기(a)를 음수로 설정해보세요.
        2. 기울기가 -1, -3, -5일 때의 그래프를 관찰하세요.
        
        **발견할 점:**
        - 음의 기울기는 그래프를 오른쪽 아래로 향하게 합니다.
        - 기울기의 절댓값이 클수록 더 가파르게 내려갑니다.
        """)
    
    with st.expander("⬆️ 절편이 증가하면 그래프는 어떻게 이동하는가?"):
        st.markdown("""
        **탐구 방법:**
        1. 기울기(a)를 고정시킵니다.
        2. 절편(b)을 천천히 증가시켜보세요.
        
        **발견할 점:**
        - 절편이 증가하면 그래프가 수직으로 위로 이동합니다.
        - 그래프의 기울기는 변하지 않습니다.
        - 기울기가 같은 그래프들은 평행합니다.
        """)
    
    with st.expander("🔗 기울기가 같은 두 그래프는 어떤 관계를 가지는가?"):
        st.markdown("""
        **탐구 방법:**
        1. 기울기(a) = 2로 고정합니다.
        2. 절편(b)을 다르게 설정하여 두 개의 그래프를 그려보세요.
        
        **발견할 점:**
        - 기울기가 같으면 그래프는 평행합니다.
        - 절편만 다르면 위아래로 평행이동합니다.
        - 이런 그래프들은 절대 만나지 않습니다.
        """)

# 학생 활동지
st.markdown("---")
st.subheader("📓 학생 활동지")

st.markdown("""
다음 질문에 대해 당신이 발견한 내용을 기록해보세요:
""")

col_act1, col_act2 = st.columns(2)

with col_act1:
    st.markdown("**[질문 1]** 기울기가 0일 때와 양수일 때의 차이점은?")
    note1 = st.text_area("기록 1:", placeholder="여기에 작성하세요...", height=80, key="note1")

with col_act2:
    st.markdown("**[질문 2]** 절편의 역할은 무엇일까?")
    note2 = st.text_area("기록 2:", placeholder="여기에 작성하세요...", height=80, key="note2")

col_act3, col_act4 = st.columns(2)

with col_act3:
    st.markdown("**[질문 3]** 이 함수의 기울기와 절편이 음수라면 그래프는 어디에 위치할까?")
    note3 = st.text_area("기록 3:", placeholder="여기에 작성하세요...", height=80, key="note3")

with col_act4:
    st.markdown("**[질문 4]** 오늘 발견한 가장 흥미로운 패턴은?")
    note4 = st.text_area("기록 4:", placeholder="여기에 작성하세요...", height=80, key="note4")

# 교사용 해설
st.markdown("---")
st.subheader("👨‍🏫 교사용 해설")

with st.expander("📚 일차함수의 핵심 개념 (클릭하여 펼쳐보기)"):
    st.markdown("""
    ### 📖 일차함수의 정의와 성질
    
    **1. 일차함수란?**
    - 일차함수는 y = ax + b 형태의 함수입니다. (a ≠ 0)
    - 그래프는 직선이며, 이를 "직선의 방정식"이라고 합니다.
    
    **2. 기울기(a)의 의미**
    - **정의**: 그래프가 올라가는 정도를 나타냅니다.
    - **계산**: 기울기 = (y의 변화량) / (x의 변화량)
    - **성질**: 
      - a > 0: 그래프가 위로 올라갑니다 (증가함수)
      - a < 0: 그래프가 아래로 내려갑니다 (감소함수)
      - a = 0: y = b로 수평선입니다
    
    **3. 절편(b)의 의미**
    - **y절편**: 그래프가 y축과 만나는 점 (0, b)
    - **x절편**: 그래프가 x축과 만나는 점 (계산: -b/a, 0)
    - **성질**: 절편은 그래프를 위아래로 평행이동시킵니다.
    
    **4. 두 점을 통한 함수 구하기**
    - 두 점 (x₁, y₁), (x₂, y₂)가 주어졌을 때:
    - 기울기: a = (y₂ - y₁) / (x₂ - x₁)
    - 절편: b = y₁ - ax₁
    
    **5. 평행과 수직**
    - **평행**: 기울기가 같은 두 직선은 평행합니다.
    - **수직**: 두 직선의 기울기의 곱이 -1이면 수직입니다.
    
    ### 📊 학습 목표 체크리스트
    
    학생이 이 활동을 통해 다음을 이해해야 합니다:
    - [ ] 기울기와 절편의 의미를 설명할 수 있다.
    - [ ] 기울기가 양수/음수일 때의 그래프 모양을 구분할 수 있다.
    - [ ] 절편의 변화가 그래프에 미치는 영향을 설명할 수 있다.
    - [ ] 두 점의 좌표로부터 함수식을 유도할 수 있다.
    - [ ] 평행 관계를 판단할 수 있다.
    """)

with st.expander("💡 지도 팁"):
    st.markdown("""
    ### 🎯 효과적인 수업 운영 방법
    
    **도입 단계:**
    1. 일차함수가 실생활에서 어떻게 사용되는지 설명합니다.
       예: 택시 요금(기본요금 + 거리에 따른 요금)
    
    **전개 단계:**
    1. 학생들에게 슬라이더로 자유롭게 탐구하도록 합니다.
    2. "그래프를 위로 올려보자" - 절편을 증가시키기
    3. "그래프를 더 가파르게 만들어보자" - 기울기 증가시키기
    4. "기울기 부호를 바꾸면?" - 음수 기울기 탐구
    
    **정리 단계:**
    1. 학생 활동지를 검토합니다.
    2. 패턴을 발견한 학생들의 설명을 듣습니다.
    3. 핵심 개념을 정리하고 강조합니다.
    
    **심화 활동:**
    1. 두 점의 좌표 입력으로 함수 구하기
    2. 기울기가 같은 함수들의 관계 찾기
    3. 실생활 함수 모델 만들기
    """)

# 하단 정보
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 12px;'>
    📈 일차함수 탐구 학습도구 v1.0 | 중학교 3학년 수학
</div>
""", unsafe_allow_html=True)
