# DataAnalyzeAgent - AI智能体Demo

## 项目概述

一个具备简单skill的AI智能体demo，基于DeepSeek API构建，集成了多种实用技能，能够通过自然语言交互完成文件操作、数据分析、图表生成等任务。

## 核心特性

### 🤖 智能对话
- 基于DeepSeek大语言模型的自然语言理解
- 支持多轮对话和上下文记忆
- 智能工具调用决策

### 🛠️ 技能系统（Skills）

项目采用模块化技能设计，当前包含以下核心技能：

#### 1. Windows命令执行技能 (WindowsCommandSkill)
- 执行Windows CMD命令
- 支持超时控制和工作目录设置
- 实时输出捕获

#### 2. 文件操作技能 (FileWriteSkill)
- 文件写入（覆盖/追加模式）
- 文件读取
- 文件删除
- 支持UTF-8编码

#### 3. 文件搜索技能 (FileSearchSkill)
- 按文件名搜索（支持通配符）
- 按扩展名搜索
- 查找最近修改的文件
- 获取文件详细信息

#### 4. 数据分析技能 (DataAnalysisSkill)
- **数据加载**：支持CSV、Excel、MySQL数据库
- **数据概览**：快速获取数据统计信息
- **图表生成**：使用Plotly生成交互式HTML图表
  - 折线图、柱状图、散点图
  - 饼图、直方图、箱线图
- **统计分析**：分布分析、相关性分析等
- **报告生成**：自动生成数据分析报告

#### 5. 分型分析技能 (FractalAnalysisSkill)
- K线图中的顶分型和底分型识别
- 支持K线合并处理
- 分型可视化标注
- 缠论技术分析支持

### 🌐 Web API服务
- RESTful API接口
- Flask框架实现
- 跨域支持
- 健康检查端点

## 技术栈

### 后端框架
- **Flask 3.0.0** - Web应用框架
- **DeepSeek API** - AI对话引擎

### 数据处理
- **Pandas 2.1.4** - 数据分析库
- **NumPy** - 数值计算

### 数据可视化
- **Plotly 5.18.0** - 交互式图表库（HTML格式）
- **Matplotlib** - 静态图表库

### 数据库
- **SQLAlchemy 2.0.23** - ORM框架
- **PyMySQL 1.1.0** - MySQL驱动

### 文件处理
- **OpenPyXL 3.1.2** - Excel文件读写

### 工具库
- **Requests 2.31.0** - HTTP客户端
- **Python-dotenv 1.0.0** - 环境变量管理

## 项目结构

```
DataAnalyzeAgent/
├── modules/                    # 核心模块
│   ├── AgentManager.py        # 智能体管理器（技能注册与调度）
│   └── DeepSeekAgent.py       # DeepSeek API封装
├── skills/                     # 技能模块
│   ├── WindowsCommandSkill.py # Windows命令执行
│   ├── FileWriteSkill.py      # 文件操作
│   ├── FileSearchSkill.py     # 文件搜索
│   ├── DataAnalysisSkill.py   # 数据分析
│   └── FractalAnalysisSkill.py# 分型分析
├── utils/                      # 工具类
│   ├── logger.py              # 日志模块
│   └── WindowsCommandExecutor.py # 命令执行器
├── tests/                      # 测试文件
│   ├── test_api.py            # API测试
│   ├── test_data_analysis.py  # 数据分析测试
│   ├── test_file_search.py    # 文件搜索测试
│   ├── test_fractal_analysis.py # 分型分析测试
│   └── ...
├── templates/                  # HTML模板（预留）
├── static/                     # 静态文件
├── analysis_output/           # 分析报告输出目录
├── app.py                      # Flask应用入口
├── config.py                   # 配置管理
├── .env                        # 环境变量配置
├── requirements.txt            # Python依赖
└── README.md                   # 项目说明
```

## 快速开始

### 1. 环境准备

```bash
# 克隆项目
git clone <repository-url>
cd DataAnalyzeAgent

# 创建虚拟环境（推荐）
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env` 并填写配置：

```env
# DeepSeek API 配置
DEEPSEEK_API_KEY=your_api_key_here
DEEPSEEK_MODEL=deepseek-chat
DEEPSEEK_API_URL=https://api.deepseek.com/v1/chat/completions

# 应用配置
APP_HOST=0.0.0.0
APP_PORT=5000
APP_DEBUG=True

# 日志配置
LOG_LEVEL=INFO
LOG_FILE=agent_interaction.log

# Agent 配置
MAX_ITERATIONS=10
TEMPERATURE=0.7
```

**获取DeepSeek API Key：**
1. 访问 [DeepSeek官网](https://platform.deepseek.com/)
2. 注册账号并获取API Key
3. 将API Key填入 `.env` 文件

### 3. 启动服务

```bash
python app.py
```

服务将在 `http://localhost:5000` 启动

### 4. 测试API

```bash
# 运行API测试
python tests/test_api.py

# 或在浏览器访问
http://localhost:5000/health
```

## API接口文档

### 基础信息
- **Base URL**: `http://localhost:5000`
- **Content-Type**: `application/json`

### 接口列表

#### 1. 健康检查
```http
GET /health
```

**响应示例：**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00"
}
```

#### 2. 获取可用技能
```http
GET /skills
```

**响应示例：**
```json
{
  "success": true,
  "skills": {
    "windows_command": {...},
    "file_operations": {...},
    "data_analysis": {...},
    ...
  }
}
```

#### 3. 聊天接口
```http
POST /chat
Content-Type: application/json

{
  "message": "请帮我查看当前目录下有哪些文件"
}
```

**响应示例：**
```json
{
  "success": true,
  "response": "当前目录下有以下文件：...",
  "conversation": [
    {"role": "user", "content": "..."},
    {"role": "assistant", "content": "..."},
    {"role": "tool", "content": "..."}
  ]
}
```

#### 4. 获取分析报告列表
```http
GET /analysis/reports
```

#### 5. 获取报告详情
```http
GET /analysis/report/{report_id}
```

## 使用示例

### 示例1：文件操作

```python
import requests

response = requests.post(
    "http://localhost:5000/chat",
    json={"message": "请在当前目录创建一个名为 hello.txt 的文件，内容是：Hello World"}
)

print(response.json()['response'])
```

### 示例2：数据分析

```python
# 1. 准备CSV文件
# 2. 通过对话加载和分析
response = requests.post(
    "http://localhost:5000/chat",
    json={"message": "请加载 data.csv 文件并生成销售额的柱状图"}
)
```

### 示例3：文件搜索

```python
response = requests.post(
    "http://localhost:5000/chat",
    json={"message": "请查找当前目录下所有的Python文件"}
)
```

## 技能开发指南

### 添加新技能

1. **创建技能类**

在 `skills/` 目录下创建新的技能文件：

```python
# skills/MyCustomSkill.py
class MyCustomSkill:
    def __init__(self):
        pass
    
    def my_function(self, param1: str, param2: int) -> dict:
        """
        技能功能描述
        
        Args:
            param1: 参数1说明
            param2: 参数2说明
            
        Returns:
            包含success字段的字典
        """
        try:
            # 实现逻辑
            result = {...}
            return {"success": True, **result}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def get_skill_info(self) -> dict:
        """返回技能元信息"""
        return {
            "name": "my_custom_skill",
            "description": "技能描述",
            "functions": {...}
        }
```

2. **注册技能**

在 `modules/AgentManager.py` 中注册：

```python
from skills.MyCustomSkill import MyCustomSkill

class AgentManager:
    def __init__(self):
        self.my_skill = MyCustomSkill()
        self._register_skills()
    
    def _register_skills(self):
        # 注册工具
        self.agent.register_tool(
            name="my_tool_name",
            description="工具描述",
            parameters={...},
            function=self.my_skill.my_function
        )
```

### 技能设计规范

- ✅ 所有方法必须返回包含 `success` 字段的字典
- ✅ 成功时返回 `{"success": True, ...}`
- ✅ 失败时返回 `{"success": False, "error": "错误信息"}`
- ✅ 提供 `get_skill_info()` 方法返回技能元信息
- ✅ 做好异常处理和日志记录

## 配置说明

### 环境变量

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| DEEPSEEK_API_KEY | DeepSeek API密钥 | 必填 |
| DEEPSEEK_MODEL | 模型名称 | deepseek-chat |
| DEEPSEEK_API_URL | API地址 | https://api.deepseek.com/v1/chat/completions |
| APP_HOST | 服务监听地址 | 0.0.0.0 |
| APP_PORT | 服务端口 | 5000 |
| APP_DEBUG | 调试模式 | True |
| LOG_LEVEL | 日志级别 | INFO |
| LOG_FILE | 日志文件路径 | agent_interaction.log |
| MAX_ITERATIONS | Agent最大迭代次数 | 10 |
| TEMPERATURE | 生成温度 | 0.7 |

### Config类

项目使用 `config.py` 统一管理配置：

```python
from config import Config

# 验证配置
is_valid, errors = Config.validate()

# 获取配置
deepseek_config = Config.get_deepseek_config()
app_config = Config.get_app_config()

# 打印配置
Config.print_config()
```

## 日志系统

项目使用统一的日志模块：

```python
from utils.logger import logger

logger.info("信息日志")
logger.warning("警告日志")
logger.error("错误日志")
```

日志配置在 `.env` 中设置，支持文件和控制台双输出。

## 测试

### 运行测试

```bash
# API测试
python tests/test_api.py

# 数据分析测试
python tests/test_data_analysis.py

# 文件搜索测试
python tests/test_file_search.py

# 分型分析测试
python tests/test_fractal_analysis.py
```

### 测试文件说明

- `test_api.py` - API接口完整测试
- `test_data_analysis.py` - 数据分析功能测试
- `test_file_search.py` - 文件搜索功能测试
- `test_fractal_analysis.py` - 分型识别测试
- `test_chart_chinese.py` - 中文图表显示测试
- `test_mysql_analysis.py` - MySQL数据分析测试
- `test_plotly_charts.py` - Plotly图表测试

## 常见问题

### 1. 无法连接到DeepSeek API

**问题：** 请求API时返回认证错误

**解决：**
- 检查 `.env` 中的 `DEEPSEEK_API_KEY` 是否正确
- 确认网络连接正常
- 验证API账户余额充足

### 2. 中文显示乱码

**问题：** 图表或文件中中文显示为方块

**解决：**
- Windows系统通常已内置中文字体
- 确保文件保存为UTF-8编码
- 检查matplotlib字体配置

### 3. 依赖安装失败

**问题：** `pip install` 时报错

**解决：**
```bash
# 升级pip
python -m pip install --upgrade pip

# 使用国内镜像
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 4. MySQL连接失败

**问题：** 无法连接MySQL数据库

**解决：**
- 确认MySQL服务正在运行
- 检查用户名、密码、端口是否正确
- 确认数据库存在且有访问权限
- 安装pymysql：`pip install pymysql`

## 项目扩展

### 可能的改进方向

1. **更多技能**
   - 网络爬虫技能
   - 邮件发送技能
   - PDF处理技能
   - 图像处理技能

2. **持久化存储**
   - 对话历史保存
   - 用户偏好存储
   - 技能执行记录

3. **用户界面**
   - Web聊天界面
   - 可视化配置面板
   - 技能市场

4. **性能优化**
   - 异步处理
   - 缓存机制
   - 并发支持

5. **安全性**
   - 用户认证
   - API限流
   - 敏感信息加密

## 贡献指南

欢迎提交Issue和Pull Request！

1. Fork本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

## 许可证

本项目仅供学习和演示使用。

## 联系方式

如有问题或建议，请通过以下方式联系：
- 提交Issue
- 发送邮件

---

**最后更新**: 2024年
**版本**: 1.0.0
