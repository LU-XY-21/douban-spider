import requests
from bs4 import BeautifulSoup
import csv
import time

# 伪装浏览器
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
}

def fetch_page(start):
    """抓取一页 Top250 页面"""
    url = f"https://movie.douban.com/top250?start={start}&filter="
    resp = requests.get(url, headers=headers, timeout=10)

    # 如果状态码不是200，打印错误
    print(f"[DEBUG] 请求 {url} 状态码：", resp.status_code)

    if resp.status_code != 200:
        print("❌ 请求失败，等待 5 秒重试…")
        time.sleep(5)
        return fetch_page(start)

    return resp.text


def parse_html(html):
    """解析页面"""
    soup = BeautifulSoup(html, "html.parser")
    items = soup.select(".item")

    data = []

    for it in items:
        title = it.select_one(".title").text
        info = it.select_one(".bd p").text.strip().split("\n")[0].strip()
        rating = it.select_one(".rating_num").text
        quote = it.select_one(".inq")
        quote = quote.text if quote else ""

        data.append([title, info, rating, quote])

    return data


def save_csv(data):
    """保存成 CSV 文件"""
    with open("douban_top250.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["标题", "信息（导演主演）", "评分", "短评"])
        writer.writerows(data)
    print("🎉 已保存到 douban_top250.csv")


def main():
    all_data = []

    print("开始抓取豆瓣 Top250…")

    for start in range(0, 250, 25):
        print(f"正在抓取第 {start+1} - {start+25} 名…")

        html = fetch_page(start)
        data = parse_html(html)

        all_data.extend(data)

        time.sleep(2)  # 防止访问过快被封

    save_csv(all_data)
    print("👌 完成！")


if __name__ == "__main__":
    main()
