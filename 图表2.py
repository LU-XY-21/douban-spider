import csv
from pyecharts.charts import Line
from pyecharts import options as opts

ranks = []
scores = []

with open("douban_top250.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for idx, row in enumerate(reader, start=1):
        ranks.append(idx)
        scores.append(float(row["评分"]))

line = (
    Line()
    .add_xaxis(ranks)
    .add_yaxis(
        "评分",
        scores,
        is_smooth=True,   # 平滑曲线
        label_opts=opts.LabelOpts(is_show=False),
        linestyle_opts=opts.LineStyleOpts(width=3),
        itemstyle_opts=opts.ItemStyleOpts(
            color="#5470C6"   # 点的颜色
        ),
        areastyle_opts=opts.AreaStyleOpts(
            opacity=0.3,
            color="rgba(84,112,198,0.3)"  # 区域颜色
        ),
    )
    .set_global_opts(
        title_opts=opts.TitleOpts(
            title="豆瓣Top250 评分趋势图（美化版）",
            subtitle="更美观、更适合展示的版本"
        ),
        xaxis_opts=opts.AxisOpts(name="排名"),
        yaxis_opts=opts.AxisOpts(name="评分", min_=7.5, max_=9.8),
        tooltip_opts=opts.TooltipOpts(trigger="axis"),
    )
)

line.render("pretty_line_chart.html")
print("已生成：pretty_line_chart.html")
