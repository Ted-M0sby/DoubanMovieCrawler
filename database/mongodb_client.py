from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
from config.settings import Config
from utils.logger import setup_logger


class MongoDBClient:
    def __init__(self):
        self.logger = setup_logger(self.__class__.__name__)
        self.config = Config()
        self.client = None
        self.db = None
        self.connect()
    
    def connect(self):
        try:
            self.client = MongoClient(self.config.MONGODB_URI)
            # 测试连接
            self.client.admin.command('ping')
            self.db = self.client[self.config.DATABASE_NAME]
            self.logger.info("MongoDB连接成功")
        except ConnectionFailure as e:
            self.logger.error(f"MongoDB连接失败: {e}")
            raise
    
    def insert_movies(self, movies):
        if not movies:
            self.logger.warning("没有电影数据可插入")
            return 0
        
        try:
            collection = self.db.movies
            
            # 批量插入，使用movie_id作为唯一标识
            operations = []
            for movie in movies:
                operations.append({
                    'updateOne': {
                        'filter': {'movie_id': movie['movie_id']},
                        'update': {'$set': movie},
                        'upsert': True
                    }
                })
            
            if operations:
                result = collection.bulk_write(operations)
                self.logger.info(f"插入/更新 {result.upserted_count + result.modified_count} 部电影")
                return result.upserted_count + result.modified_count
            
        except Exception as e:
            self.logger.error(f"插入电影数据失败: {e}")
            return 0
    
    def get_all_movies(self, limit=100, skip=0):
        try:
            collection = self.db.movies
            movies = list(collection.find({}, {'_id': 0}).skip(skip).limit(limit))
            return movies
        except Exception as e:
            self.logger.error(f"获取电影数据失败: {e}")
            return []
    
    def get_movie_by_id(self, movie_id):
        try:
            collection = self.db.movies
            movie = collection.find_one({'movie_id': movie_id}, {'_id': 0})
            return movie
        except Exception as e:
            self.logger.error(f"获取电影详情失败: {e}")
            return None
    
    def search_movies(self, keyword, limit=50):
        try:
            collection = self.db.movies
            
            # 使用正则表达式进行模糊搜索
            query = {
                '$or': [
                    {'title': {'$regex': keyword, '$options': 'i'}},
                    {'director': {'$regex': keyword, '$options': 'i'}},
                    {'actors': {'$regex': keyword, '$options': 'i'}}
                ]
            }
            
            movies = list(collection.find(query, {'_id': 0}).limit(limit))
            return movies
        except Exception as e:
            self.logger.error(f"搜索电影失败: {e}")
            return []
    
    def close(self):
        if self.client:
            self.client.close()
            self.logger.info("MongoDB连接已关闭")