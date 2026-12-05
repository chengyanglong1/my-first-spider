# my-first-spider
A simple Python web spider
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

matplotlib.rcParams['font.sans-serif'] = ['SimHei']
matplotlib.rcParams['axes.unicode_minus'] = False

print("正在读取本地数据，测试动量策略...")
df = pd.read_excel("茅台数据.xlsx")
df['日期'] = pd.to_datetime(df['日期'])

# 1. 核心逻辑：计算过去 5 天的收益率
# 如果过去5天是涨的（>0），说明有上涨动量，我们就在今天买入（Signal = 1）
df['Momentum'] = df['收盘'].pct_change(periods=5)
df['Signal'] = 0
df.loc[df['Momentum'] > 0, 'Signal'] = 1

# 2. 找出买卖点
df['Position_Change'] = df['Signal'].diff()
buy_signals = df[df['Position_Change'] == 1]
sell_signals = df[df['Position_Change'] == -1]

# 3. 计算收益（依然扣除 0.1% 的手续费）
fee_rate = 0.001
df['Daily_Return'] = df['收盘'].pct_change()
df['Strategy_Return'] = df['Signal'].shift(1) * df['Daily_Return'] - abs(df['Position_Change']) * fee_rate

df['Cumulative_Strategy'] = (1 + df['Strategy_Return']).cumprod()
df['Cumulative_Stock'] = (1 + df['Daily_Return']).cumprod()

final_strategy = (df['Cumulative_Strategy'].iloc[-1] - 1) * 100
final_stock = (df['Cumulative_Stock'].iloc[-1] - 1) * 100

print("================ 动量策略回测结果 ================")
print(f"死拿不动收益：{final_stock:.2f}%")
print(f"动量策略收益：{final_strategy:.2f}%")
print(f"共触发 {len(buy_signals)} 次买入，{len(sell_signals)} 次卖出。")
print("==================================================")

# 4. 画图
plt.figure(figsize=(14, 7))
plt.plot(df['日期'], df['收盘'], label='收盘价', color='gray', alpha=0.6)
# 标出买点（绿）和卖点（红）
plt.scatter(buy_signals['日期'], buy_signals['收盘'], marker='^', color='green', s=80, label='买入', zorder=5)
plt.scatter(sell_signals['日期'], sell_signals['收盘'], marker='v', color='red', s=80, label='卖出', zorder=5)

plt.title("茅台 (600519) - 5日动量策略回测")
plt.legend()
plt.xticks(rotation=45)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()
