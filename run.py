#!/usr/bin/env python3
"""
简化运行脚本
"""

import subprocess
import sys
import os


def install_dependencies():
    """安装项目依赖"""
    print("正在安装依赖...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("依赖安装完成")
    except subprocess.CalledProcessError:
        print("依赖安装失败，请手动运行: pip install -r requirements.txt")
        return False
    return True

ef copy_env_file():
    """复制环境配置文件"""
    if not os.path.exists('.env'):
        if os.path.exists('.env.example'):
            import shutil
            shutil.copy('.env.example', '.env')
            print("已创建.env文件，请根据实际情况修改配置")
        else:
            print("警告: .env.example文件不存在")


def main():
    print("豆瓣电影爬虫项目启动脚本")
    print("=" * 50)
    
    # 检查依赖
    if not os.path.exists('requirements.txt'):
        print("错误: requirements.txt文件不存在")
        return
    
    # 安装依赖
    if not install_dependencies():
        return
    
    # 复制环境文件
    copy_env_file()
    
    print("\n使用方法:")
    print("1. 爬取数据: python main.py --crawl")
    print("2. 启动API: python main.py --api")
    print("3. 同时执行: python main.py --crawl --api")
    
    print("\n请确保MongoDB服务已启动")
    print("配置信息请查看.env文件")


if __name__ == '__main__':
    main()