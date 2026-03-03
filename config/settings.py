import os
import sqlite3
from dotenv import load_dotenv

load_dotenv()

class Config:
    DATABASE_TYPE = os.getenv('DATABASE_TYPE', 'sqlite')
    DATABASE_NAME = os.getenv('DATABASE_NAME', 'douban_movies.db')
    
    DOUBAN_BASE_URL = os.getenv('DOUBAN_BASE_URL', 'https://movie.douban.com')
    REQUEST_TIMEOUT = int(os.getenv('REQUEST_TIMEOUT', 10))
    REQUEST_DELAY = float(os.getenv('REQUEST_DELAY', 1))
    
    API_HOST = os.getenv('API_HOST', '127.0.0.1')
    API_PORT = int(os.getenv('API_PORT', 5000))
    
    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.8,en-US;q=0.5,en;q=0.3',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
    }