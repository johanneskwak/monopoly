import streamlit as st
import pandas as pd
import random

# ==========================================
# 1. 역사적 경제 데이터 (2005 ~ 2012)
# ==========================================
HISTORICAL_DATA = {
    2005: {"news": "📈 [2005년] 경제 호황기! 수출 증가로 주식이 상승세입니다.", "assets": {"삼성전자": 10000, "NAVER": 35000, "현대차": 40000, "강남 은마아파트 (조각)": 800000, "해운대 엘시티 (조각)": 400000, "국고채 3년물": 50000}},
    2006: {"news": "🏢 [2006년] 부동산 불패! 강남 아파트 가격이 폭등합니다.", "assets": {"삼성전자": 11000, "NAVER": 40000, "현대차": 45000, "강남 은마아파트 (조각)": 1100000, "해운대 엘시티 (조각)": 450000, "국고채 3년물": 51000}},
    2007: {"전년도뉴스": "", "news": "🚀 [2007년] 펀드 열풍! 코스피 2000 돌파, 주식 시장이 뜨겁습니다.", "assets": {"삼성전자": 14000, "NAVER": 60000, "현대차": 55000, "강남 은마아파트 (조각)": 1200000, "해운대 엘시티 (조각)": 500000, "국고채 3년물": 52000}},
    2008: {"news": "🚨 [2008년] 리먼 사태 발발! 글로벌 금융위기로 주식과 부동산이 대폭락합니다!! (안전자산 국채만 상승)", "assets": {"삼성전자": 8000, "NAVER": 30000, "현대차": 25000, "강남 은마아파트 (조각)": 850000, "해운대 엘시티 (조각)": 350000, "국고채 3년물": 65000}},
    2009: {"news": "💉 [2009년] 양적완화 시작! 시장에 돈이 풀리며 자산 가격이 서서히 반등합니다.", "assets": {"삼성전자": 12000, "NAVER": 45000, "현대차": 40000, "강남 은마아파트 (조각)": 900000, "해운대 엘시티 (조각)": 380000, "국고채 3년물": 60000}},
    2010: {"news": "📱 [2010년] 스마트폰 혁명! IT 기업 주가가 크게 오르고 있습니다.", "assets": {"삼성전자": 18000, "NAVER": 70000, "현대차": 60000, "강남 은마아파트 (조각)": 950000, "해운대 엘시티 (조각)": 420000, "국고채 3년물": 58000}},
    2011: {"news": "📉 [2011년] 유럽 재정위기! 시장 변동성이 커집니다.", "assets": {"삼성전자": 19000, "NAVER": 75000, "현대차": 70000, "강남 은마아파트 (조각)": 920000, "해운대 엘시티 (조각)": 430000, "국고채 3년물": 61000}},
    2012: {"news": "🏁 [2012년] 게임 종료! 최종 자산을 결산합니다.", "assets": {"삼성전자": 25000, "NAVER": 90000, "현대차": 85000, "강남 은마아파트 (조각)": 900000, "해운대 엘시티 (조각)": 450000, "국고채 3년물": 55000}},
}
YEARS = list(HISTORICAL_DATA.keys())
END_YEAR = max(YEARS)
ANNUAL_SALARY = 20000000  # 연봉 2천만원

# ==========================================
# 2. 보드판 맵 (10칸)
# ==========================================
BOARD = [
    {"id": 0, "name": "🏁 출발 (연봉 수령)", "type": "start", "icon": "🏁"},
    {"id": 1, "name": "삼성전자", "type": "asset", "icon": "📈"},
    {"id": 2, "name": "강남 은마아파트 (조각)", "type": "asset", "icon": "🏢"},
    {"id": 3, "name": "국고채 3년물", "type": "asset", "icon": "📜"},
    {"id": 4, "name": "❓ 경제 뉴스", "type": "chance", "icon": "❓"},
    {"id": 5, "name": "NAVER", "type": "asset", "icon": "💻"},
    {"id": 6, "name": "💸 돌발 지출 (-500만)", "type": "penalty", "icon": "💸"},
    {"id": 7, "name": "해운대 엘시티 (조각)", "type": "asset", "icon": "🏖️"},
    {"id": 8, "name": "현대차", "type": "asset", "icon": "🚗"},
    {"id": 9, "name": "💸 세금 납부 (-300만)", "type": "penalty", "icon": "🏛️"},
]

# ==========================================
# 3. 게임 세션 초기화 (로그인 없음)
# ==========================================
st.set_page_config(page_title="모노폴리 금융 보드게임", layout="wide")

if "init" not in st.session_state:
    st.session_state.update({
        "init": True,
        "year": 2005,
        "cash": 100000000,
        "position": 0,
        "portfolio": {},
        "msg": "게임을 시작합니다! 주사위를 굴려주세요.",
        "game_over": False
    })

# ==========================================
# 4. 기능 함수 정의
# ==========================================
def roll_dice():
    if st.session_state["game_over"]: return
    
    # 1~4칸 랜덤 이동
    dice = random.randint(1, 4)
    old_pos = st.session_state["position"]
    new_pos = old_pos + dice
    
    msg = f"🎲 주사위 {dice}가 나왔습니다! "
    
    # 한 바퀴(출발점) 통과 시 1년 증가 및 연봉 수령
    if new_pos >= len(BOARD):
        new_pos = new_pos % len(BOARD)
        if st.session_state["year"] < END_YEAR:
            st.session_state["year"] += 1
            st.session_state["cash"] += ANNUAL_SALARY
            msg += f"\n\n🎉 출발점을 통과하여 {st.session_state['year']}년이 되었습니다! 연봉 2,000만 원을 받았습니다."
            
            # 게임 종료 체크
            if st.session_state["year"] == END_YEAR:
                st.session_state["game_over"] = True
                msg += "\n\n🏁 목표 연도에 도달하여 게임이 종료되었습니다!"
    
    st.session_state["position"] = new_pos
    current_space = BOARD[new_pos]
    
    # 도착한 칸에 따른 이벤트 처리
    if current_space["type"] == "penalty":
        penalty_amount = 5000000 if "돌발" in current_space["name"] else 3000000
        st.session_state["cash"] -= penalty_amount
        msg += f"\n\n😭 {current_space['name']} 칸에 도착했습니다. {penalty_amount:,}원이 차감됩니다."
    elif current_space["type"] == "chance":
        msg += "\n\n💡 뉴스 칸에 도착했습니다. 시대의 흐름을 잘 읽어보세요!"
    elif current_space["type"] == "start":
        msg += "\n\n🏁 출발점에 정확히 도착했습니다. 잠깐 쉬어가세요!"
    
    st.session_state["msg"] = msg

def calculate_total_wealth():
    total = st.session_state["cash"]
    prices = HISTORICAL_DATA[st.session_state["year"]]["assets"]
    for asset, qty in st.session_state["portfolio"].items():
        total += qty * prices.get(asset, 0)
    return total

# ==========================================
# 5. 메인 UI 및 보드 렌더링
# ==========================================
year = st.session_state["year"]
prices = HISTORICAL_DATA[year]["assets"]
total_wealth = calculate_total_wealth()

col_title, col_btn = st.columns([8, 2])
with col_title:
    st.title(f"🎲 금융 모노폴리: {year}년")
with col_btn:
    if st.button("🔄 게임 처음부터 다시하기"):
        st.session_state.clear()
        st.rerun()

# 그 해의 역사적 뉴스 표시
st.info(HISTORICAL_DATA[year]["news"])

if st.session_state["game_over"]:
    st.success(f"🏆 게임 종료! 당신의 최종 자산은 **{total_wealth:,.0f} 원** 입니다!")
    st.balloons()

st.markdown("---")

# 레이아웃 분리 (좌측: 내 자산 및 주사위 / 우측: 보드판 및 거래)
col_left, col_right = st.columns([1, 2])

# ----------------- 좌측: 내 자산 -----------------
with col_left:
    st.subheader("💰 내 자산 현황")
    st.metric("총 자산 (현금+평가액)", f"{total_wealth:,.0f} 원")
    st.metric("보유 현금 (총알)", f"{st.session_state['cash']:,.0f} 원")
    
    st.markdown("#### 📊 내 포트폴리오")
    if not st.session_state["portfolio"]:
        st.write("보유 자산이 없습니다.")
    else:
        for t, qty in st.session_state["portfolio"].items():
            st.write(f"- {t}: {qty}주 (현재가: {prices[t]:,}원)")
            
    st.markdown("---")
    if not st.session_state["game_over"]:
        st.button("🎲 주사위 굴리기 (1~4칸 이동)", on_click=roll_dice, use_container_width=True, type="primary")
        
    st.success(st.session_state["msg"])

# ----------------- 우측: 보드판 및 액션 -----------------
with col_right:
    st.subheader("🗺️ 보드판")
    
    # 1. 보드판 시각화 (진행 바 형태)
    board_visual = ""
    for i, space in enumerate(BOARD):
        if i == st.session_state["position"]:
            board_visual += f"**[{space['icon']} 현재위치]** ➔ "
        else:
            board_visual += f"{space['icon']} ➔ "
    st.write(board_visual[:-3]) # 마지막 화살표 제거
    
    # 2. 현재 도착한 칸 정보
    current_space = BOARD[st.session_state["position"]]
    st.markdown(f"### 📍 도착한 칸: {current_space['icon']} {current_space['name']}")
    
    # 3. 거래 패널 (자산 칸에 도착했을 때만 활성화)
    if current_space["type"] == "asset" and not st.session_state["game_over"]:
        asset_name = current_space["name"]
        asset_price = prices[asset_name]
        
        st.write(f"**현재 시장가:** {asset_price:,.0f} 원")
        
        trade_qty = st.number_input(f"{asset_name} 거래 수량", min_value=1, value=1, step=1)
        est_cost = asset_price * trade_qty
        st.caption(f"총 거래 금액: {est_cost:,.0f} 원")
        
        c1, c2 = st.columns(2)
        with c1:
            if st.button("🟢 매수하기", use_container_width=True):
                if st.session_state["cash"] >= est_cost:
                    st.session_state["cash"] -= est_cost
                    st.session_state["portfolio"][asset_name] = st.session_state["portfolio"].get(asset_name, 0) + trade_qty
                    st.session_state["msg"] = f"✅ {asset_name} {trade_qty}주 매수 완료!"
                    st.rerun()
                else:
                    st.error("잔고가 부족합니다.")
        with c2:
            if st.button("🔴 매도하기", use_container_width=True):
                if st.session_state["portfolio"].get(asset_name, 0) >= trade_qty:
                    st.session_state["cash"] += est_cost
                    st.session_state["portfolio"][asset_name] -= trade_qty
                    if st.session_state["portfolio"][asset_name] == 0:
                        del st.session_state["portfolio"][asset_name]
                    st.session_state["msg"] = f"✅ {asset_name} {trade_qty}주 매도 완료!"
                    st.rerun()
                else:
                    st.error("보유 수량이 부족합니다.")
    else:
        st.info("이 칸에서는 주식이나 부동산을 거래할 수 없습니다. 주사위를 굴려 다음 칸으로 이동하세요.")