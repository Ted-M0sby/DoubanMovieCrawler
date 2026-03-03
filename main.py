#!/usr/bin/env python3
"""
DoubanMovieCrawler - Main Program

A web crawler for collecting Douban Movie Top 250 data with REST API support.
"""

import argparse
from crawler.douban_crawler import DoubanCrawler
from config.settings import Config
from utils.logger import setup_logger

def main():
    config = Config()
    
    # 根据配置选择数据库客户端
    if config.DATABASE_TYPE == 'sqlite':
        from database.sqlite_client import SQLiteClient
    else:
        from database.mongodb_client import MongoDBClient
    logger = setup_logger('Main')
    
    parser = argparse.ArgumentParser(description='豆瓣电影爬虫')
    parser.add_argument('--crawl', action='store_true', help='执行爬虫任务')
    parser.add_argument('--api', action='store_true', help='启动API服务')
    
    args = parser.parse_args()
    
    if not (args.crawl or args.api):
        parser.print_help()
        return
    
    if args.crawl:
        logger.info("开始执行爬虫任务")
        
        # 初始化爬虫和数据库
        crawler = DoubanCrawler()
        db_client = SQLiteClient() if config.DATABASE_TYPE == 'sqlite' else MongoDBClient()
        
        try:
            # 爬取数据
            movies = crawler.crawl()
            
            if movies:
                # 存储数据
                count = db_client.insert_movies(movies)
                logger.info(f"数据存储完成，共处理 {count} 部电影")
            else:
                logger.warning("没有获取到电影数据")
        
        except Exception as e:
            logger.error(f"爬虫任务执行失败: {e}")
        
        finally:
            db_client.close()
    
    if args.api:
        logger.info("启动API服务")
        from api.app import app, config
        
        app.run(
            host=config.API_HOST,
            port=config.API_PORT,
            debug=False
        )


if __name__ == '__main__':
    main()