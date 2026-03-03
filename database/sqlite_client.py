import sqlite3
import json
from config.settings import Config
from utils.logger import setup_logger


class SQLiteClient:
    def __init__(self):
        self.logger = setup_logger(self.__class__.__name__)
        self.config = Config()
        self.conn = None
        self.connect()
        self.create_table()
    
    def connect(self):
        try:
            self.conn = sqlite3.connect(self.config.DATABASE_NAME)
            self.conn.row_factory = sqlite3.Row
            self.logger.info(f"SQLite连接成功: {self.config.DATABASE_NAME}")
        except Exception as e:
            self.logger.error(f"SQLite连接失败: {e}")
            raise
    
    def create_table(self):
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            movie_id TEXT UNIQUE,
            title TEXT NOT NULL,
            rating REAL DEFAULT 0,
            rating_count INTEGER DEFAULT 0,
            director TEXT,
            actors TEXT,
            year INTEGER,
            country TEXT,
            type TEXT,
            url TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        
        try:
            cursor = self.conn.cursor()
            cursor.execute(create_table_sql)
            self.conn.commit()
            self.logger.info("电影表创建/检查完成")
        except Exception as e:
            self.logger.error(f"创建表失败: {e}")
    
    def insert_movies(self, movies):
        if not movies:
            self.logger.warning("没有电影数据可插入")
            return 0
        
        try:
            cursor = self.conn.cursor()
            count = 0
            
            for movie in movies:
                insert_sql = """
                INSERT OR REPLACE INTO movies 
                (movie_id, title, rating, rating_count, director, actors, year, country, type, url)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """
                
                cursor.execute(insert_sql, (
                    movie['movie_id'],
                    movie['title'],
                    movie['rating'],
                    movie['rating_count'],
                    movie['director'],
                    movie['actors'],
                    movie['year'],
                    movie['country'],
                    movie['type'],
                    movie['url']
                ))
                count += 1
            
            self.conn.commit()
            self.logger.info(f"插入/更新 {count} 部电影")
            return count
            
        except Exception as e:
            self.logger.error(f"插入电影数据失败: {e}")
            return 0
    
    def get_all_movies(self, limit=100, skip=0):
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM movies ORDER BY rating DESC LIMIT ? OFFSET ?", (limit, skip))
            
            movies = []
            for row in cursor.fetchall():
                movie = dict(row)
                # 移除内部字段
                movie.pop('id', None)
                movie.pop('created_at', None)
                movie.pop('updated_at', None)
                movies.append(movie)
            
            return movies
        except Exception as e:
            self.logger.error(f"获取电影数据失败: {e}")
            return []
    
    def get_movie_by_id(self, movie_id):
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM movies WHERE movie_id = ?", (movie_id,))
            
            row = cursor.fetchone()
            if row:
                movie = dict(row)
                # 移除内部字段
                movie.pop('id', None)
                movie.pop('created_at', None)
                movie.pop('updated_at', None)
                return movie
            return None
        except Exception as e:
            self.logger.error(f"获取电影详情失败: {e}")
            return None
    
    def search_movies(self, keyword, limit=50):
        try:
            cursor = self.conn.cursor()
            
            search_sql = """
            SELECT * FROM movies 
            WHERE title LIKE ? OR director LIKE ? OR actors LIKE ?
            ORDER BY rating DESC LIMIT ?
            """
            
            search_pattern = f"%{keyword}%"
            cursor.execute(search_sql, (search_pattern, search_pattern, search_pattern, limit))
            
            movies = []
            for row in cursor.fetchall():
                movie = dict(row)
                # 移除内部字段
                movie.pop('id', None)
                movie.pop('created_at', None)
                movie.pop('updated_at', None)
                movies.append(movie)
            
            return movies
        except Exception as e:
            self.logger.error(f"搜索电影失败: {e}")
            return []
    
    def close(self):
        if self.conn:
            self.conn.close()
            self.logger.info("SQLite连接已关闭")