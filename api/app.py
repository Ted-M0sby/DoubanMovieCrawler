from flask import Flask, jsonify, request
from config.settings import Config
from utils.logger import setup_logger


app = Flask(__name__)
logger = setup_logger('API')
config = Config()

# 初始化数据库连接
if config.DATABASE_TYPE == 'sqlite':
    from database.sqlite_client import SQLiteClient
    db_client = SQLiteClient()
else:
    from database.mongodb_client import MongoDBClient
    db_client = MongoDBClient()


@app.route('/api/movies', methods=['GET'])
def get_movies():
    try:
        limit = int(request.args.get('limit', 100))
        skip = int(request.args.get('skip', 0))
        
        movies = db_client.get_all_movies(limit=limit, skip=skip)
        
        return jsonify({
            'success': True,
            'data': movies,
            'count': len(movies)
        })
    
    except Exception as e:
        logger.error(f"获取电影列表失败: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/movies/<movie_id>', methods=['GET'])
def get_movie(movie_id):
    try:
        movie = db_client.get_movie_by_id(movie_id)
        
        if movie:
            return jsonify({
                'success': True,
                'data': movie
            })
        else:
            return jsonify({
                'success': False,
                'error': '电影未找到'
            }), 404
    
    except Exception as e:
        logger.error(f"获取电影详情失败: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/search', methods=['GET'])
def search_movies():
    try:
        keyword = request.args.get('q', '')
        limit = int(request.args.get('limit', 50))
        
        if not keyword:
            return jsonify({
                'success': False,
                'error': '请输入搜索关键词'
            }), 400
        
        movies = db_client.search_movies(keyword, limit=limit)
        
        return jsonify({
            'success': True,
            'data': movies,
            'count': len(movies)
        })
    
    except Exception as e:
        logger.error(f"搜索电影失败: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'success': True,
        'message': '服务运行正常'
    })


if __name__ == '__main__':
    logger.info(f"启动API服务: {config.API_HOST}:{config.API_PORT}")
    app.run(
        host=config.API_HOST,
        port=config.API_PORT,
        debug=False
    )