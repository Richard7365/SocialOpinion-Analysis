import pandas as pd
import random
from datetime import datetime, timedelta
import os

# 自动创建data文件夹
if not os.path.exists("data"):
    os.makedirs("data")

# 读取你下载的微博数据集（不用改文件名）
df = pd.read_excel("weibo_senti_100k.xlsx", engine="openpyxl")

# 统一字段名（把sentence改成content）
df.rename(columns={"sentence": "content"}, inplace=True)

# 只取前5000条，体量适中适合练习
df = df.head(5000)

# 删除空文本
df = df[df["content"].notna()]
df = df[df["content"] != ""]

# 补充模拟字段，让项目更真实
df["platform"] = "微博"
# 生成2026年最近1个月的发布时间
start_date = datetime(2026, 5, 10)
def random_time():
    delta = timedelta(days=random.randint(0, 30))
    return (start_date + delta).strftime("%Y-%m-%d %H:%M:%S")
df["publish_time"] = df.apply(lambda x: random_time(), axis=1)
# 模拟地域
area_list = ["北京","上海","广州","深圳","成都","重庆","杭州","武汉"]
df["location"] = [random.choice(area_list) for _ in range(len(df))]

# 保存标准格式数据
df = df[["content", "platform", "publish_time", "location"]]
df.to_csv("data/clean_data.csv", index=False, encoding="utf-8-sig")
print(f" 数据预处理完成！共{len(df)}条有效数据")
print("文件已保存到：data/clean_data.csv")
print("\n前5条数据预览：")
print(df.head())