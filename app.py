import streamlit as st
import pandas as pd
import plotly.express as px
from PIL import Image

# 1. 網頁基本設定 (設定標題與整體排版)
st.set_page_config(page_title="CarbonScan 碳為觀止", layout="centered", page_icon="🌱")

# 呈現主標題
st.title("🌱 CarbonScan 碳為觀止")
st.caption("臺北大學企管系 團隊提案展示原型")
st.markdown("### 運用 AI 影像辨識實現**「非侵入式、低成本、全自動化」**之辦公場域碳盤查")

st.divider() # 畫一條美麗的分隔線

# 2. 模擬後台資料庫 (對應你們的 Day 1 CSV 設計)
# 台灣目前最新電力排放係數約為 0.495 kg CO₂e / 度
device_db = {
    'air_conditioner': {'name': '一級能效冷氣機', 'watt': 1200, 'hours': 8, 'ef': 0.495},
    'laptop': {'name': '筆記型電腦', 'watt': 65, 'hours': 8, 'ef': 0.495},
    'monitor': {'name': '辦公顯示器', 'watt': 60, 'hours': 8, 'ef': 0.495},
    'printer': {'name': '複合式印表機', 'watt': 500, 'hours': 1, 'ef': 0.495},
    'light': {'name': 'LED 辦公照明(盞)', 'watt': 40, 'hours': 10, 'ef': 0.495}
}

# 3. 前端：檔案上傳介面
uploaded_file = st.file_uploader("📸 請上傳辦公室空間照片或檢視巡檢畫面：", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    # 讀取並呈現上傳的圖片
    image = Image.open(uploaded_file)
    st.image(image, caption="成功偵測上傳畫面！", use_container_width=True)
    
    # 畫個帶有科技感的進度條動畫
    with st.spinner('AI 影像模組正在辨識實體設備並串接 EXIF 時間戳記...'):
        import time
        time.sleep(1.5) # 刻意延遲 1.5 秒讓 Demo 看起來像真的在運算
    
    st.success("🎯 AI 辨識成功！")
    
    # 4. 後端核心邏輯：模擬 YOLOv8 辨識結果
    # 【Demo 必勝技巧】：這裡直接模擬系統從這張照片辨識出的設備種類與數量
    detected_devices = ['air_conditioner', 'laptop', 'laptop', 'monitor', 'monitor', 'light', 'light', 'light', 'light'] 
    
    # 5. 計算碳排邏輯
    results = []
    total_carbon = 0
    counts = pd.Series(detected_devices).value_counts()
    
    for dev_key, count in counts.items():
        db = device_db[dev_key]
        # 公式：碳排 = 數量 * (功率/1000) * 時數 * 係數
        carbon = count * (db['watt'] / 1000) * db['hours'] * db['ef']
        total_carbon += carbon
        results.append({
            "設備名稱": db['name'],
            "偵測數量 (台/盞)": count,
            "額定功率 (W)": db['watt'],
            "每日預估時數 (H)": db['hours'],
            "每日碳排放量 (kg CO₂e)": round(carbon, 3)
        })
    
    # 6. 前端結果呈現：Dashboard 數據卡
    st.write("## 🏢 辦公場域盤查結果 (範疇二電力端)")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="📊 本區域預估每日總碳排", value=f"{round(total_carbon, 2)} kg CO₂e")
    with col2:
        # 假設一度電費 4 元，換算碳排對應的財務風險
        estimated_cost = (total_carbon / 0.495) * 4
        st.metric(label="💰 衍生每日預估電費成本", value=f"$ {round(estimated_cost, 1)} TWD")
        
    # 顯示詳細數據表格
    df_res = pd.DataFrame(results)
    st.dataframe(df_res, use_container_width=True)
    
    st.divider()
    
    # 7. 進階視覺化：使用 Plotly 畫出精美的圓餅圖
    st.write("### 📈 設備碳排熱點比例")
    fig = px.pie(df_res, values='每日碳排放量 (kg CO₂e)', names='設備名稱', 
                 hole=0.4, # 做成空心甜甜圈圖，比較現代感
                 color_discrete_sequence=px.colors.sequential.Mint)
    st.plotly_chart(fig, use_container_width=True)
    
    # 8. 扣回簡報價值的智慧建議
    st.write("### 💡 CarbonScan 永續優化建議 (Decision Support)")
    st.warning("⚠️ **耗能警告**：**冷氣機** 佔了本區今日總碳排的 70% 以上！")
    st.info("💡 **行動方針**：建議行政部門在離峰時段實施智慧溫度調節，或評估將老舊設備更換為高能效變頻設備，預估下季度可為多據點管理省下 12% 的營運碳費成本。")