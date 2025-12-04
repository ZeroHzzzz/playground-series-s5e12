import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import missingno as msno 
from ydata_profiling import ProfileReport

df = pd.read_csv('data/train.csv')

# profile = ProfileReport(df, title="Diabetes Data Report")
# profile.to_file("report.html")

# 分布直方图
# plt.figure(figsize=(8, 5))
# sns.histplot(df['age'], kde=True, bins=30)
# plt.title('Age Distribution')
# plt.xlabel('Age')
# plt.show()

# 箱线图
# plt.figure(figsize=(6, 4))
# sns.boxplot(x=df['bmi'])
# plt.title('bmi')
# plt.show()

# 基本统计摘要
# print(df['gender'].describe())

# 查看每列缺失数量和比例
# missing = df.isnull().sum()
# missing_pct = missing / len(df) * 100
# missing_df = pd.DataFrame({
#     'Missing Count': missing,
#     'Missing %': missing_pct
# }).sort_values('Missing Count', ascending=False)

# print(missing_df[missing_df['Missing Count'] > 0])
