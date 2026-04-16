"""
日志模块使用示例
演示如何在不同场景下使用日志功能
"""

# 方法1: 导入默认 logger（最简单）
from utils.logger import logger

logger.info("这是使用默认 logger 的示例")


# 方法2: 创建自定义名称的 logger
from utils.logger import setup_logger

custom_logger = setup_logger('MyCustomModule')
custom_logger.info("这是自定义名称的 logger")


# 方法3: 获取已存在的 logger
from utils.logger import get_logger

existing_logger = get_logger('MyCustomModule')
existing_logger.warning("获取已存在的 logger")


# 方法4: 在不同级别记录日志
def example_logging():
    """日志级别使用示例"""
    test_logger = setup_logger('ExampleLogger')
    
    # DEBUG: 详细的调试信息
    test_logger.debug("调试信息：变量值 x=10, y=20")
    
    # INFO: 一般信息
    test_logger.info("程序正常运行")
    
    # WARNING: 警告信息（不影响运行）
    test_logger.warning("配置文件不存在，使用默认配置")
    
    # ERROR: 错误信息（影响功能）
    test_logger.error("数据库连接失败")
    
    # CRITICAL: 严重错误（可能导致程序崩溃）
    test_logger.critical("系统资源耗尽")


# 方法5: 在类中使用日志
class MyClass:
    def __init__(self):
        self.logger = setup_logger('MyClass')
        self.logger.info("MyClass 实例已创建")
    
    def do_something(self):
        self.logger.info("执行某个操作")
        try:
            # 模拟可能的错误
            result = 1 / 0
        except Exception as e:
            self.logger.error(f"操作失败: {str(e)}", exc_info=True)


# 方法6: 格式化日志消息
def format_example():
    """格式化日志示例"""
    fmt_logger = setup_logger('FormatExample')
    
    name = "张三"
    age = 25
    score = 95.5
    
    # 使用 f-string 格式化
    fmt_logger.info(f"用户 {name} 年龄 {age} 岁，分数 {score}")
    
    # 使用 % 格式化
    fmt_logger.info("用户 %s 年龄 %d 岁，分数 %.1f", name, age, score)


if __name__ == '__main__':
    print("=" * 60)
    print("日志模块使用示例")
    print("=" * 60)
    
    print("\n1. 默认 logger 示例:")
    logger.info("Hello from default logger")
    
    print("\n2. 自定义 logger 示例:")
    custom_logger = setup_logger('TestModule')
    custom_logger.info("Hello from custom logger")
    
    print("\n3. 不同日志级别示例:")
    example_logging()
    
    print("\n4. 类中使用日志示例:")
    obj = MyClass()
    obj.do_something()
    
    print("\n5. 格式化日志示例:")
    format_example()
    
    print("\n✅ 所有示例执行完成")
    print("📝 查看日志文件了解详细信息")
