import streamlit as st
import time
from datetime import datetime
import random

# ═══════════════════════════════════════════════════════════════
# 🎮 魔法騎士的終極挑戰 - 瘋狂點擊遊戲 🎮
# ═══════════════════════════════════════════════════════════════

# 客製化樣式 (Fantasy Theme)
def set_custom_theme():
    custom_css = """
    <style>
    /* 主容器背景 */
    .main {
        background: linear-gradient(135deg, #2C1B47 0%, #1A3A52 100%);
    }
    
    /* 標題樣式 */
    .title-container {
        text-align: center;
        color: #FFD700;
        font-size: 2.5em;
        font-weight: bold;
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.8);
        margin-bottom: 20px;
    }
    
    /* 計分板背景 */
    .scoreboard {
        background: rgba(255, 215, 0, 0.1);
        border: 2px solid #FFD700;
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        text-align: center;
    }
    
    /* 點擊按鈕效果 */
    .click-button {
        background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
        border: none;
        border-radius: 50%;
        padding: 60px;
        font-size: 3em;
        cursor: pointer;
        box-shadow: 0 4px 15px rgba(255, 215, 0, 0.5);
        transition: all 0.2s;
    }
    
    .click-button:hover {
        transform: scale(1.1);
        box-shadow: 0 6px 20px rgba(255, 215, 0, 0.8);
    }
    
    .click-button:active {
        transform: scale(0.95);
    }
    
    /* 教官語音區 */
    .coach-message {
        background: rgba(0, 206, 209, 0.2);
        border-left: 4px solid #00CED1;
        padding: 15px;
        border-radius: 5px;
        margin: 15px 0;
        font-style: italic;
        color: #00CED1;
    }
    
    /* 進度條樣式 */
    .energy-bar {
        background: linear-gradient(90deg, #FF0000 0%, #FFD700 50%, #00FF00 100%);
        height: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
# 遊戲狀態初始化
# ═══════════════════════════════════════════════════════════════

def initialize_game():
    """初始化遊戲狀態"""
    if 'game_started' not in st.session_state:
        st.session_state.game_started = False
        st.session_state.game_over = False
        st.session_state.click_count = 0
        st.session_state.energy = 100
        st.session_state.start_time = None
        st.session_state.game_duration = 30  # 30秒
        st.session_state.last_click_time = 0
        st.session_state.last_ai_response = "準備好了嗎？點擊開始你的冒險！"
        st.session_state.energy_recovered_this_frame = 0

def start_game():
    """開始遊戲"""
    st.session_state.game_started = True
    st.session_state.game_over = False
    st.session_state.start_time = time.time()
    st.session_state.click_count = 0
    st.session_state.energy = 100
    st.session_state.clicks_in_game_session = 0

def get_time_remaining():
    """計算剩餘時間"""
    if not st.session_state.game_started or st.session_state.start_time is None:
        return st.session_state.game_duration
    
    elapsed = time.time() - st.session_state.start_time
    remaining = st.session_state.game_duration - elapsed
    return max(0, remaining)

def handle_click():
    """處理點擊事件"""
    if not st.session_state.game_started or st.session_state.game_over:
        return
    
    if st.session_state.energy >= 1:
        st.session_state.click_count += 1
        st.session_state.energy -= 1
        st.session_state.last_click_time = time.time()
        st.session_state.clicks_in_game_session += 1

def update_game_state():
    """更新遊戲狀態"""
    if not st.session_state.game_started:
        return
    
    time_remaining = get_time_remaining()
    
    # 計時結束
    if time_remaining <= 0:
        st.session_state.game_over = True
        st.session_state.game_started = False
        return
    
    # 能量恢復邏輯
    current_time = time.time()
    if current_time - st.session_state.last_click_time > 0.3:  # 0.3秒無點擊
        energy_recovery = 2  # 每次恢復2點
        if st.session_state.energy < 100:
            st.session_state.energy = min(100, st.session_state.energy + energy_recovery)

def get_weather_state():
    """根據分數返回天氣狀態和顏色"""
    score = st.session_state.click_count
    
    weather_data = {
        'emoji': '🌧️',
        'name': '雨天',
        'color': '#2C46A0',
        'bg_gradient': 'linear-gradient(135deg, #2C46A0 0%, #1A3A6B 100%)'
    }
    
    if score <= 10:
        weather_data = {
            'emoji': '🌧️',
            'name': '雨天',
            'color': '#2C46A0',
            'bg_gradient': 'linear-gradient(135deg, #2C46A0 0%, #1A3A6B 100%)'
        }
    elif score <= 25:
        weather_data = {
            'emoji': '⛅',
            'name': '陰天',
            'color': '#696969',
            'bg_gradient': 'linear-gradient(135deg, #696969 0%, #454545 100%)'
        }
    elif score <= 50:
        weather_data = {
            'emoji': '🌤️',
            'name': '晴天',
            'color': '#FFD700',
            'bg_gradient': 'linear-gradient(135deg, #FFD700 0%, #FFA500 100%)'
        }
    else:
        weather_data = {
            'emoji': '☀️',
            'name': '烈日',
            'color': '#FF6347',
            'bg_gradient': 'linear-gradient(135deg, #FF6347 0%, #DC143C 100%)'
        }
    
    return weather_data

def get_ai_coach_response():
    """生成AI教官的激勵語言"""
    score = st.session_state.click_count
    energy = st.session_state.energy
    
    if score < 10:
        responses = [
            "🔥 熱血沸騰！開始你的冒險吧！",
            "⚔️ 手速要快！點擊才能變強！",
            "💪 來吧，一個騎士從不退縮！",
        ]
    elif score < 25:
        responses = [
            "⚡ 很棒！保持這個節奏！",
            "🎯 精準的打擊！繼續！",
            "🏆 你正在進步，不要停下！",
        ]
    elif score < 50:
        responses = [
            "🔥 驚人的表現！你是真正的戰士！",
            "⭐ 這就是我要的速度！",
            "🚀 你快要成為傳奇了！",
        ]
    else:
        responses = [
            "👑 不可思議！你是騎士中的王者！",
            "💎 傳奇級別的表現！",
            "🌟 你已經超越凡人的極限！",
        ]
    
    # 如果能量不足，加入警告
    if energy <= 10:
        responses.append("⚠️ 能量即將耗盡！小心！")
    
    return random.choice(responses)

def render_game_ui():
    """渲染遊戲主介面"""
    # 設置主題
    set_custom_theme()
    
    # 標題
    st.markdown(
        '<div class="title-container">🏰 魔法騎士的終極挑戰 🏰</div>',
        unsafe_allow_html=True
    )
    
    # 天氣效果區
    weather = get_weather_state()
    st.markdown(
        f"<h2 style='text-align: center; color: {weather['color']}; text-shadow: 2px 2px 4px rgba(0,0,0,0.5);'>"
        f"{weather['emoji']} {weather['name']} {weather['emoji']}</h2>",
        unsafe_allow_html=True
    )
    
    # 遊戲說明
    with st.expander("📖 遊戲說明", expanded=False):
        st.markdown("""
        ### 🎮 遊戲規則
        - **遊戲時間**: 30秒內盡可能點擊
        - **每次點擊**: +1 分、-1 能量
        - **勝利條件**: 分數越高越好！
        
        ### ⚡ 能量系統
        - **初始能量**: 100
        - **能量用途**: 點擊消耗能量
        - **能量恢復**: 無點擊時每秒恢復 2 點
        - **最大值**: 100
        
        ### 🌦️ 天氣系統
        根據分數動態變化背景氛圍：
        - 🌧️ **0-10 分**: 雨天（沮喪氣氛）
        - ⛅ **11-25 分**: 陰天（平淡氣氛）
        - 🌤️ **26-50 分**: 晴天（溫暖氣氛）
        - ☀️ **51+ 分**: 烈日（炎熱氣氛）
        
        ### 🏆 評分等級
        | 分數 | 稱號 | 描述 |
        |------|------|------|
        | < 15 | 🔰 初級騎士 | 冒險才剛開始 |
        | 15-29 | ⚔️ 見習騎士 | 展現基本技能 |
        | 30-49 | 🏆 資深騎士 | 真正的戰鬥高手 |
        | 50-74 | 👑 傳奇騎士 | 達到傳奇級別 |
        | 75+ | 💎 魔法王者 | 超越凡人極限 |
        
        ### 💡 遊戲提示
        - 🎯 保持手速，持續點擊
        - ⚡ 監控能量條，適當休息讓能量恢復
        - 🔥 熱血教官會給予實時激勵
        - 📊 分數越高，天氣變化越明顯
        """)
    
    if not st.session_state.game_started and not st.session_state.game_over:
        # 遊戲未開始
        st.markdown(
            '<div class="scoreboard">'
            '<h3>📊 點擊遊戲</h3>'
            '<p>在30秒內盡可能地點擊，提升你的魔法力量！</p>'
            '</div>',
            unsafe_allow_html=True
        )
        
        if st.button("🎯 開始遊戲", use_container_width=True, key="start_btn"):
            start_game()
            st.rerun()
    
    elif st.session_state.game_started and not st.session_state.game_over:
        # 遊戲進行中
        update_game_state()
        
        time_remaining = get_time_remaining()
        
        # 計分板
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(
                f'<div class="scoreboard">'
                f'<p style="color: #FFD700; font-size: 1.5em;">⏱️ {time_remaining:.1f}s</p>'
                f'</div>',
                unsafe_allow_html=True
            )
        
        with col2:
            st.markdown(
                f'<div class="scoreboard">'
                f'<p style="color: #00CED1; font-size: 1.5em;">🎯 {st.session_state.click_count}</p>'
                f'</div>',
                unsafe_allow_html=True
            )
        
        with col3:
            energy_percentage = (st.session_state.energy / 100) * 100
            energy_color = '#00FF00' if energy_percentage > 50 else '#FFD700' if energy_percentage > 20 else '#FF0000'
            st.markdown(
                f'<div class="scoreboard">'
                f'<p style="color: {energy_color}; font-size: 1.5em;">⚡ {st.session_state.energy}/100</p>'
                f'</div>',
                unsafe_allow_html=True
            )
        
        # 能量條
        st.markdown(f'<div class="energy-bar" style="width: {energy_percentage}%;"></div>', unsafe_allow_html=True)
        
        # 大型點擊按鈕
        st.markdown("<br>", unsafe_allow_html=True)
        col_center = st.columns([1, 2, 1])
        with col_center[1]:
            if st.button("⚔️\n點\n擊\n我", use_container_width=True, key="click_button"):
                handle_click()
                st.session_state.last_ai_response = get_ai_coach_response()
                st.rerun()
        
        # AI教官語音區
        st.markdown(
            f'<div class="coach-message">💬 教官：{st.session_state.last_ai_response}</div>',
            unsafe_allow_html=True
        )
        
        # 驅動重新渲染以更新計時器
        st.markdown(
            '<script>setTimeout(function() { location.reload(); }, 500);</script>',
            unsafe_allow_html=True
        )
    
    elif st.session_state.game_over:
        # 遊戲結束
        st.markdown(
            f'<div class="scoreboard">'
            f'<h2 style="color: #FFD700;">🎮 遊戲結束 🎮</h2>'
            f'<h1 style="color: #00CED1; font-size: 3em;">最終分數: {st.session_state.click_count}</h1>'
            f'</div>',
            unsafe_allow_html=True
        )
        
        # 評價系統
        score = st.session_state.click_count
        if score < 15:
            rank = "🔰 初級騎士"
            message = "你的冒險才剛開始！繼續訓練，成為真正的戰士！"
        elif score < 30:
            rank = "⚔️ 見習騎士"
            message = "很不錯！你展現了基本的戰鬥技能！"
        elif score < 50:
            rank = "🏆 資深騎士"
            message = "驚人的表現！你是一個真正的戰鬥高手！"
        elif score < 75:
            rank = "👑 傳奇騎士"
            message = "傑出！你已經達到傳奇級別！"
        else:
            rank = "💎 魔法王者"
            message = "不可思議！你已經成為傳奇中的傳奇！"
        
        st.markdown(
            f'<div class="coach-message">'
            f'<h3>{rank}</h3>'
            f'<p>{message}</p>'
            f'</div>',
            unsafe_allow_html=True
        )
        
        # 重新開始按鈕
        if st.button("🔄 再玩一次", use_container_width=True, key="restart_btn"):
            st.session_state.game_started = False
            st.session_state.game_over = False
            st.session_state.click_count = 0
            st.session_state.energy = 100
            st.session_state.last_ai_response = "準備好了嗎？點擊開始你的冒險！"
            st.rerun()

# ═══════════════════════════════════════════════════════════════
# 主應用程式入口
# ═══════════════════════════════════════════════════════════════

def main():
    """主程式"""
    st.set_page_config(
        page_title="🎮 魔法騎士的終極挑戰",
        page_icon="⚔️",
        layout="centered",
        initial_sidebar_state="collapsed"
    )
    
    # 初始化遊戲
    initialize_game()
    
    # 渲染遊戲UI
    render_game_ui()

if __name__ == "__main__":
    main()
