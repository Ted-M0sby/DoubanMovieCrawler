# DoubanMovieCrawler

一个基于Python的豆瓣电影数据爬虫系统，用于爬取和分析豆瓣电影信息。

## 功能特性

- 爬取豆瓣电影Top 250数据
- 数据存储到SQLite/MongoDB
- 提供REST API查询接口
- 支持定时更新数据

## 技术栈

- Python 3.8+
- Requests (HTTP请求)
- BeautifulSoup (HTML解析)
- SQLite/MongoDB (数据存储)
- Flask (Web框架)

## 项目结构

```
DoubanMovieCrawler/
├── crawler/           # 爬虫模块
├── database/          # 数据库操作
├── api/               # API接口
├── utils/             # 工具函数
├── config/            # 配置文件
└── main.py            # 主程序
```

## 快速开始

1. 安装依赖：`pip install -r requirements.txt`
2. 配置数据库连接信息
3. 运行爬虫：`python main.py --crawl`
4. 启动API服务：`python main.py --api`