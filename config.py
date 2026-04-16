import os
from dotenv import load_dotenv
from typing import Optional

# 加载 .env 文件
load_dotenv()


class Config:
    """应用配置管理类"""
    
    # DeepSeek API 配置
    DEEPSEEK_API_KEY: str = os.getenv("DEEPSEEK_API_KEY", "your-api-key-here")
    DEEPSEEK_MODEL: str = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")
    DEEPSEEK_API_URL: str = os.getenv("DEEPSEEK_API_URL", "https://api.deepseek.com/v1/chat/completions")
    
    # 应用配置
    APP_HOST: str = os.getenv("APP_HOST", "0.0.0.0")
    APP_PORT: int = int(os.getenv("APP_PORT", "5000"))
    APP_DEBUG: bool = os.getenv("APP_DEBUG", "True").lower() in ("true", "1", "yes")
    
    # 日志配置
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE: str = os.getenv("LOG_FILE", "agent_interaction.log")
    
    # Agent 配置
    MAX_ITERATIONS: int = int(os.getenv("MAX_ITERATIONS", "5"))
    TEMPERATURE: float = float(os.getenv("TEMPERATURE", "0.7"))
    
    @classmethod
    def validate(cls) -> tuple[bool, list[str]]:
        """
        验证配置是否有效
        
        Returns:
            (是否有效, 错误信息列表)
        """
        errors = []
        
        if not cls.DEEPSEEK_API_KEY:
            errors.append("DEEPSEEK_API_KEY 未配置")
        
        if not cls.DEEPSEEK_API_URL:
            errors.append("DEEPSEEK_API_URL 未配置")
        
        if cls.APP_PORT < 1 or cls.APP_PORT > 65535:
            errors.append("APP_PORT 必须在 1-65535 范围内")
        
        if cls.MAX_ITERATIONS < 1:
            errors.append("MAX_ITERATIONS 必须大于 0")
        
        if cls.TEMPERATURE < 0 or cls.TEMPERATURE > 2:
            errors.append("TEMPERATURE 必须在 0-2 范围内")
        
        return (len(errors) == 0, errors)
    
    @classmethod
    def get_deepseek_config(cls) -> dict:
        """获取 DeepSeek 相关配置"""
        return {
            "api_key": cls.DEEPSEEK_API_KEY,
            "model": cls.DEEPSEEK_MODEL,
            "api_url": cls.DEEPSEEK_API_URL
        }
    
    @classmethod
    def get_app_config(cls) -> dict:
        """获取应用相关配置"""
        return {
            "host": cls.APP_HOST,
            "port": cls.APP_PORT,
            "debug": cls.APP_DEBUG
        }
    
    @classmethod
    def get_agent_config(cls) -> dict:
        """获取 Agent 相关配置"""
        return {
            "max_iterations": cls.MAX_ITERATIONS,
            "temperature": cls.TEMPERATURE
        }
    
    @classmethod
    def get_log_config(cls) -> dict:
        """获取日志相关配置"""
        return {
            "level": cls.LOG_LEVEL,
            "file": cls.LOG_FILE
        }
    
    @classmethod
    def print_config(cls):
        """打印当前配置（隐藏敏感信息）"""
        print("=" * 60)
        print("当前配置信息:")
        print("=" * 60)
        
        # DeepSeek 配置
        print("\n【DeepSeek API 配置】")
        if cls.DEEPSEEK_API_KEY:
            # 显示 API Key 的前8位和后4位，中间用*替代
            key_length = len(cls.DEEPSEEK_API_KEY)
            if key_length > 12:
                masked_key = cls.DEEPSEEK_API_KEY[:8] + '*' * (key_length - 12) + cls.DEEPSEEK_API_KEY[-4:]
            else:
                masked_key = cls.DEEPSEEK_API_KEY[:4] + '****'
            print(f"  API Key: {masked_key} (长度: {key_length})")
        else:
            print(f"  API Key: ❌ 未配置")
        print(f"  Model: {cls.DEEPSEEK_MODEL}")
        print(f"  API URL: {cls.DEEPSEEK_API_URL}")
        
        # 应用配置
        print("\n【应用配置】")
        print(f"  Host: {cls.APP_HOST}")
        print(f"  Port: {cls.APP_PORT}")
        print(f"  Debug: {cls.APP_DEBUG}")
        
        # Agent 配置
        print("\n【Agent 配置】")
        print(f"  Max Iterations: {cls.MAX_ITERATIONS}")
        print(f"  Temperature: {cls.TEMPERATURE}")
        
        # 日志配置
        print("\n【日志配置】")
        print(f"  Level: {cls.LOG_LEVEL}")
        print(f"  File: {cls.LOG_FILE}")
        
        print("\n" + "=" * 60)
