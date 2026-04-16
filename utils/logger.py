"""
日志配置模块
提供统一的日志初始化和管理功能
"""
import logging
import os
from config import Config


def setup_logger(name: str = None, level: str = None, log_file: str = None) -> logging.Logger:
    """
    创建并配置日志记录器
    
    Args:
        name: 日志记录器名称，默认为根日志记录器
        level: 日志级别 (DEBUG, INFO, WARNING, ERROR, CRITICAL)，默认从配置读取
        log_file: 日志文件路径，默认从配置读取
        
    Returns:
        配置好的 Logger 对象
    """
    # 获取日志配置
    log_config = Config.get_log_config()
    
    # 使用传入参数或配置文件的值
    logger_name = name or 'DataAnalyzeAgent'
    log_level = level or log_config['level']
    log_filepath = log_file or log_config['file']
    
    # 创建 logger
    logger = logging.getLogger(logger_name)
    logger.setLevel(getattr(logging, log_level.upper(), logging.INFO))
    
    # 避免重复添加 handler
    if logger.handlers:
        return logger
    
    # 创建格式化器
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # 创建文件处理器
    try:
        # 确保日志目录存在
        log_dir = os.path.dirname(log_filepath)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        file_handler = logging.FileHandler(log_filepath, encoding='utf-8')
        file_handler.setLevel(getattr(logging, log_level.upper(), logging.INFO))
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    except Exception as e:
        print(f"警告: 无法创建日志文件 {log_filepath}: {e}")
    
    # 创建控制台处理器
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    return logger


def get_logger(name: str = None) -> logging.Logger:
    """
    获取已配置的日志记录器
    
    Args:
        name: 日志记录器名称
        
    Returns:
        Logger 对象
    """
    return logging.getLogger(name or 'DataAnalyzeAgent')


# 创建默认的日志记录器实例
logger = setup_logger()


if __name__ == '__main__':
    # 测试日志配置
    test_logger = setup_logger('TestLogger')
    
    test_logger.debug("这是一条调试信息")
    test_logger.info("这是一条普通信息")
    test_logger.warning("这是一条警告信息")
    test_logger.error("这是一条错误信息")
    test_logger.critical("这是一条严重错误信息")
    
    print("\n✅ 日志配置测试完成")
    print(f"📝 日志文件: {Config.get_log_config()['file']}")
