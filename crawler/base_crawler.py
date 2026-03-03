import requests
import time
from bs4 import BeautifulSoup
from config.settings import Config
from utils.logger import setup_logger


class BaseCrawler:
    def __init__(self):
        self.logger = setup_logger(self.__class__.__name__)
        self.config = Config()
        self.session = requests.Session()
        self.session.headers.update(self.config.HEADERS)
    
    def get_page(self, url, params=None):
        try:
            response = self.session.get(url, params=params, timeout=self.config.REQUEST_TIMEOUT)
            response.raise_for_status()
            return response.text
        except requests.RequestException as e:
            self.logger.error(f"请求失败: {url}, 错误: {e}")
            return None
    
    def parse_html(self, html):
        if html:
            return BeautifulSoup(html, 'html.parser')
        return None
    
    def delay(self):
        time.sleep(self.config.REQUEST_DELAY)
    
    def crawl(self, *args, **kwargs):
        raise NotImplementedError("子类必须实现crawl方法")