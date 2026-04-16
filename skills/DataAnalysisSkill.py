import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import os
import json
from typing import Dict, List, Optional, Any
from datetime import datetime
import warnings

# 忽略警告
warnings.filterwarnings('ignore')


class DataAnalysisSkill:
    """数据分析技能 - 支持CSV、Excel文件和数据库分析"""
    
    def __init__(self, output_dir: str = "analysis_output"):
        self.output_dir = output_dir
        self.analysis_results = {}
        
        # 确保输出目录存在
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        # 设置 Plotly 默认模板
        import plotly.io as pio
        pio.templates.default = "plotly_white"
    
    def load_csv(self, file_path: str, encoding: str = 'utf-8', separator: str = ',') -> dict:
        """
        加载 CSV 文件
        
        Args:
            file_path: CSV 文件路径
            encoding: 文件编码
            separator: 分隔符
            
        Returns:
            包含数据信息的字典
        """
        try:
            if not os.path.exists(file_path):
                return {
                    "success": False,
                    "error": f"文件不存在: {file_path}"
                }
            
            df = pd.read_csv(file_path, encoding=encoding, sep=separator)
            
            return {
                "success": True,
                "data": df,
                "shape": df.shape,
                "columns": df.columns.tolist(),
                "dtypes": df.dtypes.astype(str).to_dict(),
                "message": f"成功加载 CSV 文件，共 {df.shape[0]} 行，{df.shape[1]} 列"
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"加载 CSV 文件失败: {str(e)}"
            }
    
    def load_excel(self, file_path: str, sheet_name: str = None) -> dict:
        """
        加载 Excel 文件
        
        Args:
            file_path: Excel 文件路径
            sheet_name: 工作表名称，None 表示第一个工作表
            
        Returns:
            包含数据信息的字典
        """
        try:
            if not os.path.exists(file_path):
                return {
                    "success": False,
                    "error": f"文件不存在: {file_path}"
                }
            
            df = pd.read_excel(file_path, sheet_name=sheet_name, engine='openpyxl')
            
            return {
                "success": True,
                "data": df,
                "shape": df.shape,
                "columns": df.columns.tolist(),
                "dtypes": df.dtypes.astype(str).to_dict(),
                "message": f"成功加载 Excel 文件，共 {df.shape[0]} 行，{df.shape[1]} 列"
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"加载 Excel 文件失败: {str(e)}"
            }
    
    def load_mysql_database(self, host: str, port: int, user: str, password: str, 
                           database: str, query: str, charset: str = 'utf8mb4') -> dict:
        """
        从 MySQL 数据库加载数据
        
        Args:
            host: MySQL 服务器地址
            port: MySQL 端口（默认3306）
            user: 用户名
            password: 密码
            database: 数据库名
            query: SQL 查询语句
            charset: 字符集（默认utf8mb4）
            
        Returns:
            包含数据信息的字典
        """
        try:
            from sqlalchemy import create_engine
            
            # 构建 MySQL 连接字符串
            connection_string = f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}?charset={charset}"
            
            engine = create_engine(connection_string, pool_pre_ping=True)
            df = pd.read_sql_query(query, engine)
            
            # 关闭引擎
            engine.dispose()
            
            return {
                "success": True,
                "data": df,
                "shape": df.shape,
                "columns": df.columns.tolist(),
                "dtypes": df.dtypes.astype(str).to_dict(),
                "message": f"成功从 MySQL 数据库 '{database}' 加载数据，共 {df.shape[0]} 行，{df.shape[1]} 列"
            }
            
        except ImportError:
            return {
                "success": False,
                "error": "缺少 pymysql 依赖，请安装: pip install pymysql"
            }
        except Exception as e:
            error_msg = str(e)
            # 提供更友好的错误信息
            if "Access denied" in error_msg:
                error_msg = "MySQL 访问被拒绝，请检查用户名和密码"
            elif "Unknown database" in error_msg:
                error_msg = f"数据库不存在，请检查数据库名是否正确"
            elif "Can't connect" in error_msg or "Connection refused" in error_msg:
                error_msg = f"无法连接到 MySQL 服务器，请检查主机地址和端口"
            
            return {
                "success": False,
                "error": f"MySQL 数据库查询失败: {error_msg}"
            }
    
    def load_database(self, connection_string: str, query: str) -> dict:
        """
        从数据库加载数据（通用方法，支持多种数据库）
        
        Args:
            connection_string: 数据库连接字符串
            query: SQL 查询语句
            
        Returns:
            包含数据信息的字典
        """
        try:
            from sqlalchemy import create_engine
            
            engine = create_engine(connection_string, pool_pre_ping=True)
            df = pd.read_sql_query(query, engine)
            
            # 关闭引擎
            engine.dispose()
            
            return {
                "success": True,
                "data": df,
                "shape": df.shape,
                "columns": df.columns.tolist(),
                "dtypes": df.dtypes.astype(str).to_dict(),
                "message": f"成功从数据库加载数据，共 {df.shape[0]} 行，{df.shape[1]} 列"
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"数据库查询失败: {str(e)}"
            }
    
    def get_data_overview(self, data_id: str) -> dict:
        """
        获取数据概览
        
        Args:
            data_id: 数据标识
            
        Returns:
            数据概览信息
        """
        if data_id not in self.analysis_results:
            return {
                "success": False,
                "error": f"未找到数据: {data_id}"
            }
        
        result = self.analysis_results[data_id]
        df = result.get('data')
        
        if df is None:
            return {
                "success": False,
                "error": "数据为空"
            }
        
        # 基本统计信息
        overview = {
            "success": True,
            "data_id": data_id,
            "shape": df.shape,
            "rows": df.shape[0],
            "columns": df.shape[1],
            "column_names": df.columns.tolist(),
            "dtypes": df.dtypes.astype(str).to_dict(),
            "missing_values": df.isnull().sum().to_dict(),
            "memory_usage": df.memory_usage(deep=True).sum() / 1024 ** 2,  # MB
        }
        
        # 数值列的统计描述
        numeric_cols = df.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            desc = df[numeric_cols].describe()
            overview['numeric_statistics'] = desc.to_dict()
        
        # 分类列的唯一值数量
        categorical_cols = df.select_dtypes(include=['object', 'category']).columns
        if len(categorical_cols) > 0:
            overview['categorical_info'] = {
                col: {
                    "unique_count": df[col].nunique(),
                    "top_values": df[col].value_counts().head(5).to_dict()
                }
                for col in categorical_cols
            }
        
        return overview
    
    def generate_chart(self, data_id: str, chart_type: str, x_column: str, 
                      y_column: str = None, title: str = None, 
                      additional_params: dict = None) -> dict:
        """
        生成图表（使用 Plotly）
        
        Args:
            data_id: 数据标识
            chart_type: 图表类型 (bar, line, pie, scatter, histogram, box, heatmap)
            x_column: X轴列名
            y_column: Y轴列名（可选）
            title: 图表标题
            additional_params: 额外参数
            
        Returns:
            包含图表信息的字典
        """
        if data_id not in self.analysis_results:
            return {
                "success": False,
                "error": f"未找到数据: {data_id}"
            }
        
        try:
            df = self.analysis_results[data_id]['data']
            
            if x_column not in df.columns:
                return {
                    "success": False,
                    "error": f"列 '{x_column}' 不存在"
                }
            
            if y_column and y_column not in df.columns:
                return {
                    "success": False,
                    "error": f"列 '{y_column}' 不存在"
                }
            
            # 创建图表
            fig = None
            
            if chart_type == 'bar':
                if y_column:
                    fig = px.bar(df, x=x_column, y=y_column, title=title or f'{y_column} by {x_column}')
                else:
                    count_data = df[x_column].value_counts().head(10).reset_index()
                    count_data.columns = [x_column, 'count']
                    fig = px.bar(count_data, x=x_column, y='count', title=title or f'{x_column} 分布')
                    
            elif chart_type == 'line':
                if y_column:
                    fig = px.line(df, x=x_column, y=y_column, title=title or f'{y_column} 趋势')
                else:
                    return {
                        "success": False,
                        "error": "折线图需要指定 Y 轴列"
                    }
                    
            elif chart_type == 'pie':
                count_data = df[x_column].value_counts().head(10).reset_index()
                count_data.columns = [x_column, 'count']
                fig = px.pie(count_data, values='count', names=x_column, 
                           title=title or f'{x_column} 占比')
                
            elif chart_type == 'scatter':
                if y_column:
                    fig = px.scatter(df, x=x_column, y=y_column, 
                                   title=title or f'{y_column} vs {x_column}')
                else:
                    return {
                        "success": False,
                        "error": "散点图需要指定 Y 轴列"
                    }
                    
            elif chart_type == 'histogram':
                fig = px.histogram(df, x=x_column, nbins=30, 
                                 title=title or f'{x_column} 分布')
                
            elif chart_type == 'box':
                fig = px.box(df, y=x_column, title=title or f'{x_column} 箱线图')
                
            elif chart_type == 'heatmap':
                numeric_df = df.select_dtypes(include=['number'])
                if numeric_df.shape[1] > 1:
                    corr_matrix = numeric_df.corr()
                    fig = px.imshow(corr_matrix, text_auto=True, 
                                  color_continuous_scale='RdBu_r',
                                  title=title or '相关系数热力图')
                else:
                    return {
                        "success": False,
                        "error": "热力图需要多个数值列"
                    }
            else:
                return {
                    "success": False,
                    "error": f"不支持的图表类型: {chart_type}"
                }
            
            # 更新布局
            fig.update_layout(
                title_font_size=16,
                title_x=0.5,
                width=1200,
                height=600,
                font=dict(family="Microsoft YaHei, SimHei, sans-serif", size=12)
            )
            
            # 保存图表为 HTML
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            chart_filename = f"chart_{data_id}_{chart_type}_{timestamp}.html"
            chart_path = os.path.join(self.output_dir, chart_filename)
            fig.write_html(chart_path, include_plotlyjs='cdn', full_html=True)
            
            # 读取 HTML 内容
            with open(chart_path, 'r', encoding='utf-8') as f:
                chart_html = f.read()
            
            chart_info = {
                "success": True,
                "chart_type": chart_type,
                "chart_path": chart_path,
                "chart_html": chart_html,
                "title": title or f"{chart_type} Chart",
                "x_column": x_column,
                "y_column": y_column,
                "timestamp": datetime.now().isoformat()
            }
            
            # 保存图表信息
            if 'charts' not in self.analysis_results[data_id]:
                self.analysis_results[data_id]['charts'] = []
            self.analysis_results[data_id]['charts'].append(chart_info)
            
            return chart_info
            
        except Exception as e:
            return {
                "success": False,
                "error": f"生成图表失败: {str(e)}"
            }
    
    def perform_statistical_analysis(self, data_id: str, analysis_type: str, 
                                    columns: List[str] = None) -> dict:
        """
        执行统计分析
        
        Args:
            data_id: 数据标识
            analysis_type: 分析类型 (correlation, distribution, comparison)
            columns: 要分析的列
            
        Returns:
            分析结果
        """
        if data_id not in self.analysis_results:
            return {
                "success": False,
                "error": f"未找到数据: {data_id}"
            }
        
        try:
            df = self.analysis_results[data_id]['data']
            
            if columns:
                df_subset = df[columns]
            else:
                df_subset = df.select_dtypes(include=['number'])
            
            result = {
                "success": True,
                "analysis_type": analysis_type,
                "timestamp": datetime.now().isoformat()
            }
            
            if analysis_type == 'correlation':
                corr_matrix = df_subset.corr()
                result['correlation_matrix'] = corr_matrix.round(3).to_dict()
                
            elif analysis_type == 'distribution':
                result['statistics'] = df_subset.describe().to_dict()
                result['skewness'] = df_subset.skew().to_dict()
                result['kurtosis'] = df_subset.kurtosis().to_dict()
                
            elif analysis_type == 'comparison':
                result['group_statistics'] = {}
                for col in df_subset.columns:
                    result['group_statistics'][col] = {
                        "mean": float(df_subset[col].mean()),
                        "median": float(df_subset[col].median()),
                        "std": float(df_subset[col].std()),
                        "min": float(df_subset[col].min()),
                        "max": float(df_subset[col].max())
                    }
            else:
                return {
                    "success": False,
                    "error": f"不支持的分析类型: {analysis_type}"
                }
            
            # 保存分析结果
            if 'analyses' not in self.analysis_results[data_id]:
                self.analysis_results[data_id]['analyses'] = []
            self.analysis_results[data_id]['analyses'].append(result)
            
            return result
            
        except Exception as e:
            return {
                "success": False,
                "error": f"统计分析失败: {str(e)}"
            }
    
    def generate_report(self, data_id: str, report_title: str = None, 
                       include_charts: bool = True) -> dict:
        """
        生成完整的数据分析报告
        
        Args:
            data_id: 数据标识
            report_title: 报告标题
            include_charts: 是否包含图表
            
        Returns:
            报告内容
        """
        if data_id not in self.analysis_results:
            return {
                "success": False,
                "error": f"未找到数据: {data_id}"
            }
        
        try:
            result = self.analysis_results[data_id]
            df = result['data']
            
            # 报告标题
            if not report_title:
                report_title = f"数据分析报告 - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
            
            report = {
                "report_id": f"report_{data_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                "title": report_title,
                "generated_at": datetime.now().isoformat(),
                "data_source": result.get('source', 'Unknown'),
                "executive_summary": {},
                "data_overview": {},
                "statistical_analysis": [],
                "visualizations": [],
                "insights": [],
                "recommendations": []
            }
            
            # 执行摘要
            report['executive_summary'] = {
                "total_records": int(df.shape[0]),
                "total_columns": int(df.shape[1]),
                "numeric_columns": int(len(df.select_dtypes(include=['number']).columns)),
                "categorical_columns": int(len(df.select_dtypes(include=['object', 'category']).columns)),
                "missing_values_total": int(df.isnull().sum().sum()),
                "data_completeness": f"{(1 - df.isnull().sum().sum() / (df.shape[0] * df.shape[1])) * 100:.2f}%"
            }
            
            # 数据概览
            overview = self.get_data_overview(data_id)
            if overview['success']:
                report['data_overview'] = {
                    "columns": overview['column_names'],
                    "data_types": overview['dtypes'],
                    "missing_values": overview['missing_values'],
                    "memory_usage_mb": round(overview['memory_usage'], 2)
                }
            
            # 统计分析
            if 'analyses' in result:
                report['statistical_analysis'] = result['analyses']
            
            # 可视化图表
            if include_charts and 'charts' in result:
                for chart in result['charts']:
                    report['visualizations'].append({
                        "type": chart['chart_type'],
                        "title": chart['title'],
                        "chart_path": chart['chart_path'],
                        "timestamp": chart['timestamp']
                    })
            
            # 自动生成洞察
            insights = self._generate_insights(df)
            report['insights'] = insights
            
            # 生成建议
            recommendations = self._generate_recommendations(df, insights)
            report['recommendations'] = recommendations
            
            # 保存报告
            report_filename = f"{report['report_id']}.json"
            report_path = os.path.join(self.output_dir, report_filename)
            
            # 移除 base64 数据以减小文件大小
            report_for_save = json.loads(json.dumps(report, default=str))
            
            with open(report_path, 'w', encoding='utf-8') as f:
                json.dump(report_for_save, f, ensure_ascii=False, indent=2, default=str)
            
            report['report_path'] = report_path
            
            # 保存完整报告（包含 base64）
            self.analysis_results[data_id]['report'] = report
            
            return {
                "success": True,
                "report": report,
                "message": f"报告生成成功: {report_path}"
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"生成报告失败: {str(e)}"
            }
    
    def _generate_insights(self, df: pd.DataFrame) -> List[Dict]:
        """自动生成数据洞察"""
        insights = []
        
        # 检查缺失值
        missing = df.isnull().sum()
        missing_cols = missing[missing > 0]
        if len(missing_cols) > 0:
            insights.append({
                "type": "data_quality",
                "title": "发现缺失值",
                "description": f"共有 {len(missing_cols)} 列存在缺失值，总计 {missing.sum()} 个缺失值",
                "details": missing_cols.to_dict(),
                "severity": "medium"
            })
        
        # 数值列的异常值检测
        numeric_cols = df.select_dtypes(include=['number']).columns
        for col in numeric_cols:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            outliers = ((df[col] < (Q1 - 1.5 * IQR)) | (df[col] > (Q3 + 1.5 * IQR))).sum()
            
            if outliers > 0:
                insights.append({
                    "type": "outlier",
                    "title": f"列 '{col}' 存在异常值",
                    "description": f"检测到 {outliers} 个异常值 ({outliers/len(df)*100:.1f}%)",
                    "severity": "low"
                })
        
        # 高相关性检测
        if len(numeric_cols) > 1:
            corr_matrix = df[numeric_cols].corr()
            for i in range(len(corr_matrix.columns)):
                for j in range(i+1, len(corr_matrix.columns)):
                    corr_value = corr_matrix.iloc[i, j]
                    if abs(corr_value) > 0.8:
                        insights.append({
                            "type": "correlation",
                            "title": f"高度相关: {corr_matrix.columns[i]} 和 {corr_matrix.columns[j]}",
                            "description": f"相关系数: {corr_value:.3f}",
                            "severity": "high"
                        })
        
        # 数据分布洞察
        for col in numeric_cols:
            skewness = df[col].skew()
            if abs(skewness) > 1:
                direction = "右偏" if skewness > 0 else "左偏"
                insights.append({
                    "type": "distribution",
                    "title": f"列 '{col}' 分布{direction}",
                    "description": f"偏度: {skewness:.3f}，数据分布不均匀",
                    "severity": "medium"
                })
        
        return insights
    
    def _generate_recommendations(self, df: pd.DataFrame, insights: List[Dict]) -> List[str]:
        """基于洞察生成建议"""
        recommendations = []
        
        # 基于缺失值的建议
        missing_total = df.isnull().sum().sum()
        if missing_total > 0:
            recommendations.append(
                f"数据完整性: 发现 {missing_total} 个缺失值，建议进行数据清洗或使用插值方法处理"
            )
        
        # 基于异常值的建议
        outlier_insights = [i for i in insights if i['type'] == 'outlier']
        if outlier_insights:
            recommendations.append(
                "异常值处理: 检测到异常值，建议审查这些数据点或考虑使用稳健的统计方法"
            )
        
        # 基于相关性的建议
        corr_insights = [i for i in insights if i['type'] == 'correlation']
        if corr_insights:
            recommendations.append(
                "多重共线性: 发现高度相关的变量，在建模时可能需要考虑特征选择或降维"
            )
        
        # 通用建议
        recommendations.append(
            "数据探索: 建议进行更深入的特征工程和数据变换以提升分析效果"
        )
        recommendations.append(
            "可视化分析: 建议使用交互式可视化工具进一步探索数据模式"
        )
        
        return recommendations
    
    def get_skill_info(self) -> dict:
        """获取技能信息"""
        return {
            "name": "data_analysis",
            "description": "数据分析技能，支持CSV、Excel文件和MySQL数据库的数据分析、图表生成和报告生成",
            "functions": {
                "load_csv": {
                    "description": "加载CSV文件进行数据分析",
                    "parameters": {
                        "file_path": {"type": "string", "description": "CSV文件路径"},
                        "encoding": {"type": "string", "description": "文件编码，默认utf-8"},
                        "separator": {"type": "string", "description": "分隔符，默认逗号"}
                    }
                },
                "load_excel": {
                    "description": "加载Excel文件进行数据分析",
                    "parameters": {
                        "file_path": {"type": "string", "description": "Excel文件路径"},
                        "sheet_name": {"type": "string", "description": "工作表名称（可选）"}
                    }
                },
                "load_mysql_database": {
                    "description": "从MySQL数据库加载数据进行分析",
                    "parameters": {
                        "host": {"type": "string", "description": "MySQL服务器地址"},
                        "port": {"type": "number", "description": "MySQL端口，默认3306"},
                        "user": {"type": "string", "description": "用户名"},
                        "password": {"type": "string", "description": "密码"},
                        "database": {"type": "string", "description": "数据库名"},
                        "query": {"type": "string", "description": "SQL查询语句"},
                        "charset": {"type": "string", "description": "字符集，默认utf8mb4"}
                    }
                },
                "load_database": {
                    "description": "从数据库加载数据进行分析（通用方法）",
                    "parameters": {
                        "connection_string": {"type": "string", "description": "数据库连接字符串"},
                        "query": {"type": "string", "description": "SQL查询语句"}
                    }
                },
                "get_data_overview": {
                    "description": "获取数据概览信息",
                    "parameters": {
                        "data_id": {"type": "string", "description": "数据标识"}
                    }
                },
                "generate_chart": {
                    "description": "生成数据可视化图表",
                    "parameters": {
                        "data_id": {"type": "string", "description": "数据标识"},
                        "chart_type": {
                            "type": "string", 
                            "description": "图表类型",
                            "enum": ["bar", "line", "pie", "scatter", "histogram", "box", "heatmap"]
                        },
                        "x_column": {"type": "string", "description": "X轴列名"},
                        "y_column": {"type": "string", "description": "Y轴列名（可选）"},
                        "title": {"type": "string", "description": "图表标题"}
                    }
                },
                "perform_statistical_analysis": {
                    "description": "执行统计分析",
                    "parameters": {
                        "data_id": {"type": "string", "description": "数据标识"},
                        "analysis_type": {
                            "type": "string",
                            "description": "分析类型",
                            "enum": ["correlation", "distribution", "comparison"]
                        },
                        "columns": {"type": "array", "description": "要分析的列（可选）"}
                    }
                },
                "generate_report": {
                    "description": "生成完整的数据分析报告",
                    "parameters": {
                        "data_id": {"type": "string", "description": "数据标识"},
                        "report_title": {"type": "string", "description": "报告标题"},
                        "include_charts": {"type": "boolean", "description": "是否包含图表"}
                    }
                }
            }
        }
