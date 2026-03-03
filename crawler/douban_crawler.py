import re
from .base_crawler import BaseCrawler


class DoubanCrawler(BaseCrawler):
    def __init__(self):
        super().__init__()
        self.base_url = self.config.DOUBAN_BASE_URL
    
    def get_top250_urls(self):
        urls = []
        for start in range(0, 250, 25):
            url = f"{self.base_url}/top250?start={start}&filter="
            urls.append(url)
        return urls
    
    def parse_movie_list(self, soup):
        movies = []
        items = soup.find_all('div', class_='item')
        
        self.logger.info(f"找到 {len(items)} 个电影项目")
        
        for item in items:
            movie = self.parse_movie_item(item)
            if movie:
                movies.append(movie)
        
        return movies
    
    def parse_movie_item(self, item):
        try:
            # 电影链接和ID - 修复选择器
            title_div = item.find('div', class_='info')
            if not title_div:
                return None
                
            title_link = title_div.find('a')
            if not title_link:
                return None
            
            movie_url = title_link.get('href')
            movie_id = re.search(r'subject/(\d+)/', movie_url)
            movie_id = movie_id.group(1) if movie_id else None
            
            # 电影标题
            title = title_link.get_text().strip() if title_link else ""
            
            # 评分
            rating_span = item.find('span', class_='rating_num')
            rating = float(rating_span.get_text()) if rating_span else 0.0
            
            # 评价人数 - 修复选择器
            rating_div = item.find('div', class_='star')
            if rating_div:
                rating_text = rating_div.get_text()
                people_match = re.search(r'(\d+)人评价', rating_text)
                people_count = int(people_match.group(1)) if people_match else 0
            else:
                people_count = 0
            
            # 导演和演员
            info_div = item.find('div', class_='bd')
            info_p = info_div.find('p') if info_div else None
            info_text = info_p.get_text().strip() if info_p else ""
            
            # 提取导演和演员信息
            director_actor_match = re.search(r'导演: (.+?)主演: (.+)', info_text)
            if director_actor_match:
                director = director_actor_match.group(1).strip()
                actors = director_actor_match.group(2).strip()
            else:
                director_match = re.search(r'导演: (.+)', info_text)
                director = director_match.group(1).strip() if director_match else ""
                actors = ""
            
            # 年份和国家
            year_country_match = re.search(r'(\d{4})s*/(.+?)/', info_text)
            if year_country_match:
                year = int(year_country_match.group(1))
                country = year_country_match.group(2).strip()
            else:
                year = 0
                country = ""
            
            # 类型
            type_match = re.search(r'/(.+?)\s*$', info_text)
            movie_type = type_match.group(1).strip() if type_match else ""
            
            movie_data = {
                'movie_id': movie_id,
                'title': title,
                'rating': rating,
                'rating_count': people_count,
                'director': director,
                'actors': actors,
                'year': year,
                'country': country,
                'type': movie_type,
                'url': movie_url
            }
            
            return movie_data
            
        except Exception as e:
            self.logger.error(f"解析电影信息失败: {e}")
            return None
    
    def crawl(self):
        self.logger.info("开始爬取豆瓣电影Top 250")
        
        all_movies = []
        urls = self.get_top250_urls()
        
        for i, url in enumerate(urls):
            self.logger.info(f"正在爬取第 {i+1} 页: {url}")
            
            html = self.get_page(url)
            if html:
                soup = self.parse_html(html)
                if soup:
                    movies = self.parse_movie_list(soup)
                    all_movies.extend(movies)
                    self.logger.info(f"第 {i+1} 页爬取完成，获取 {len(movies)} 部电影")
            
            self.delay()
        
        self.logger.info(f"爬取完成，总共获取 {len(all_movies)} 部电影")
        return all_movies