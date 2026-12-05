import requests
from bs4 import BeautifulSoup

# 1. 目标网址
url = "http://example.com"

# 2. 发请求拿网页
response = requests.get(url)

# 3. 解析网页提取标题
soup = BeautifulSoup(response.text, 'html.parser')
print("网页标题是：", soup.title.string)
