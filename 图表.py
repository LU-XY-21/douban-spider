import pandas as pd
from pyecharts.charts import Line
from pyecharts import options as opts

# 读取 CSV 文件
df = pd.read_csv("douban_top250.csv")

# 添加排名列
df["rank"] = range(1, len(df) + 1)

# 创建折线图
line = (
    Line()
    .add_xaxis(df["rank"].tolist())
    .add_yaxis(
        "评分",
        df["评分"].tolist(),
        is_smooth=True,
        label_opts=opts.LabelOpts(is_show=False),
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(title="豆瓣Top250：评分随排名变化图"),
        xaxis_opts=opts.AxisOpts(name="排名"),
        yaxis_opts=opts.AxisOpts(name="评分"),
        tooltip_opts=opts.TooltipOpts(trigger="axis"),
    )
)

# 导出图表
line.render("douban_top250_line.html")
print("图表已生成：douban_top250_line.html")
