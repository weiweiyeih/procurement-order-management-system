import streamlit as st
import pandas as pd
from datetime import datetime, date
from utils.db_helper import init_db, add_order, get_all_orders, update_status

st.set_page_config(page_title="Procurement Order Management", layout="wide")

# 初始化資料庫
init_db()

st.title("📦 Procurement Order Management System")

# Sidebar 導覽
menu = ["新增訂單", "訂單清單", "交期警示", "供應商績效"]
choice = st.sidebar.radio("功能選單", menu)

# 頁面 1：新增訂單
if choice == "新增訂單":
    st.subheader("📝 新增訂單")

    # 使用 form 來自動清除欄位
    with st.form("order_form", clear_on_submit=True):
        supplier = st.text_input("供應商名稱")
        item = st.text_input("品名 / 零件名稱")
        quantity = st.number_input("數量", min_value=1, step=1)
        unit = st.text_input("單位", value="個")
        unit_price = st.number_input("單價", min_value=0.0, step=0.1)
        delivery_date = st.date_input("預計交期", min_value=date.today())
        remarks = st.text_area("備註", "")
        submitted = st.form_submit_button("建立訂單", type="primary")

        if submitted:
            if supplier and item:
                po_number = f"PO{datetime.now().strftime('%Y%m%d%H%M%S')}"
                add_order(
                    po_number,
                    supplier,
                    item,
                    quantity,
                    unit,
                    unit_price,
                    str(delivery_date),
                    remarks,
                )
                st.success(f"✅ 訂單 {po_number} 已建立")
            else:
                st.warning("請填寫供應商與品名")

# 頁面 2：訂單清單
elif choice == "訂單清單":
    st.subheader("📋 所有訂單")
    data = get_all_orders()
    if data:
        df = pd.DataFrame(
            data,
            columns=[
                "ID",
                "PO編號",
                "供應商",
                "品名",
                "數量",
                "單位",
                "單價",
                "總價",
                "下單日期",
                "交期",
                "狀態",
                "備註",
            ],
        )

        st.dataframe(df, use_container_width=True)

        # 狀態更新
        st.write("### 更新訂單狀態")

        # 建立訂單ID對應表
        order_dict = {row["PO編號"]: row for _, row in df.iterrows()}
        po_numbers = list(order_dict.keys())

        selected_po_number = st.selectbox(
            "選擇訂單",
            po_numbers,
            format_func=lambda x: f"{x} - {order_dict[x]['供應商']} ({order_dict[x]['狀態']})",
        )

        if selected_po_number:
            selected_order = order_dict[selected_po_number]

            col1, col2 = st.columns([3, 1])

            with col1:
                new_status = st.selectbox(
                    "選擇新狀態", ["Pending", "Shipped", "Completed", "Delayed"]
                )

            with col2:
                st.write("")  # 對齊按鈕
                if st.button("確認更新", type="primary"):
                    update_status(selected_order["ID"], new_status)
                    st.success(
                        f"✅ 訂單 {selected_po_number} 狀態已更新為 {new_status}"
                    )
                    st.rerun()
    else:
        st.info("目前沒有任何訂單資料。")

# 頁面 3：交期警示
elif choice == "交期警示":
    st.subheader("⏰ 交期延遲警示")
    data = get_all_orders()
    if data:
        df = pd.DataFrame(
            data,
            columns=[
                "ID",
                "PO編號",
                "供應商",
                "品名",
                "數量",
                "單位",
                "單價",
                "總價",
                "下單日期",
                "交期",
                "狀態",
                "備註",
            ],
        )
        today = pd.Timestamp(datetime.now().date())
        df["交期"] = pd.to_datetime(df["交期"])
        delayed = df[(df["交期"] < today) & (df["狀態"] != "Completed")]
        if not delayed.empty:
            delayed = delayed.copy()
            delayed["延遲天數"] = (today - delayed["交期"]).dt.days
            delayed["交期"] = delayed["交期"].dt.date
            st.error("⚠️ 以下訂單已延遲交期：")
            st.dataframe(delayed, use_container_width=True)
        else:
            st.success("✅ 目前沒有延遲訂單")
    else:
        st.info("目前沒有任何訂單資料。")


# 頁面 4：供應商績效報表
elif choice == "供應商績效":
    st.subheader("📊 供應商準時交貨率報表")

    data = get_all_orders()
    if data:
        df = pd.DataFrame(
            data,
            columns=[
                "ID",
                "PO編號",
                "供應商",
                "品名",
                "數量",
                "單位",  # 新增欄位
                "單價",
                "總價",
                "下單日期",
                "交期",
                "狀態",
                "備註",
            ],
        )
        # 轉換日期
        df["交期"] = pd.to_datetime(df["交期"]).dt.date
        df["下單日期"] = pd.to_datetime(df["下單日期"]).dt.date

        # 計算每個供應商的總訂單數
        total_orders = df.groupby("供應商").size()

        # 計算準時交貨訂單數
        on_time_orders = df[df["狀態"] == "Completed"].groupby("供應商").size()

        # 合併計算準時率
        perf_df = pd.DataFrame(
            {"總訂單數": total_orders, "準時交貨數": on_time_orders}
        ).fillna(0)
        perf_df["準時交貨率 (%)"] = (
            perf_df["準時交貨數"] / perf_df["總訂單數"] * 100
        ).round(2)

        st.dataframe(perf_df, use_container_width=True)

        # 畫圖
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(8, 4))
        perf_df.sort_values("準時交貨率 (%)", ascending=False)[
            "準時交貨率 (%)"
        ].plot.bar(ax=ax, color="skyblue")
        ax.set_ylabel("On-Time Delivery Rate (%)")
        ax.set_xlabel("Supplier")
        ax.set_title("Supplier On-Time Delivery Rate")
        plt.xticks(rotation=45)
        plt.tight_layout()

        st.pyplot(fig)

    else:
        st.info("目前沒有任何訂單資料。")
