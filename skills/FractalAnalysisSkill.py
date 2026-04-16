"""
缠论分型识别技能
识别日线数据中的顶分型和底分型
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple
from datetime import datetime


class FractalAnalysisSkill:
    """缠论分型分析技能 - 识别顶分型和底分型"""
    
    def __init__(self):
        """初始化分型分析技能"""
        pass
    
    def identify_fractals(
        self,
        df: pd.DataFrame,
        include_kline_combine: bool = True
    ) -> dict:
        """
        识别日线数据中的顶分型和底分型
        
        Args:
            df: 包含 OHLC 数据的 DataFrame，必须包含列：
                - trade_date: 交易日期
                - open: 开盘价
                - high: 最高价
                - low: 最低价
                - close: 收盘价
            include_kline_combine: 是否包含K线合并处理（默认True）
            
        Returns:
            包含分型信息的字典
        """
        try:
            # 验证必要列
            required_columns = ['trade_date', 'high', 'low']
            if not all(col in df.columns for col in required_columns):
                return {
                    "success": False,
                    "error": f"缺少必要列，需要: {required_columns}"
                }
            
            # 复制数据框以避免修改原始数据
            data = df.copy()
            
            # 确保按日期排序
            if 'trade_date' in data.columns:
                data = data.sort_values('trade_date').reset_index(drop=True)
            
            # K线合并处理（如果需要）
            if include_kline_combine:
                data = self._combine_klines(data)
            
            # 识别顶分型和底分型
            top_fractals = []
            bottom_fractals = []
            
            # 遍历数据，寻找分型
            for i in range(1, len(data) - 1):
                prev_high = data.iloc[i-1]['high']
                curr_high = data.iloc[i]['high']
                next_high = data.iloc[i+1]['high']
                
                prev_low = data.iloc[i-1]['low']
                curr_low = data.iloc[i]['low']
                next_low = data.iloc[i+1]['low']
                
                # 顶分型：中间K线高点最高，且左右K线高点都低于中间
                if curr_high > prev_high and curr_high > next_high:
                    top_fractal = {
                        "index": int(i),
                        "trade_date": str(data.iloc[i]['trade_date']),
                        "type": "top",
                        "price": float(curr_high),
                        "open": float(data.iloc[i]['open']) if 'open' in data.columns else None,
                        "close": float(data.iloc[i]['close']) if 'close' in data.columns else None,
                        "high": float(curr_high),
                        "low": float(data.iloc[i]['low']) if 'low' in data.columns else None,
                        "description": f"顶分型 - 高点: {curr_high:.2f}"
                    }
                    top_fractals.append(top_fractal)
                
                # 底分型：中间K线低点最低，且左右K线低点都高于中间
                if curr_low < prev_low and curr_low < next_low:
                    bottom_fractal = {
                        "index": int(i),
                        "trade_date": str(data.iloc[i]['trade_date']),
                        "type": "bottom",
                        "price": float(curr_low),
                        "open": float(data.iloc[i]['open']) if 'open' in data.columns else None,
                        "close": float(data.iloc[i]['close']) if 'close' in data.columns else None,
                        "high": float(data.iloc[i]['high']) if 'high' in data.columns else None,
                        "low": float(curr_low),
                        "description": f"底分型 - 低点: {curr_low:.2f}"
                    }
                    bottom_fractals.append(bottom_fractal)
            
            # 构建返回结果
            result = {
                "success": True,
                "total_klines": len(data),
                "top_fractals_count": len(top_fractals),
                "bottom_fractals_count": len(bottom_fractals),
                "top_fractals": top_fractals,
                "bottom_fractals": bottom_fractals,
                "kline_combined": include_kline_combine,
                "message": f"识别完成: 共 {len(top_fractals)} 个顶分型, {len(bottom_fractals)} 个底分型"
            }
            
            # 添加统计信息
            if top_fractals:
                result['top_fractal_stats'] = {
                    "highest_price": max(f['price'] for f in top_fractals),
                    "lowest_price": min(f['price'] for f in top_fractals),
                    "average_price": round(np.mean([f['price'] for f in top_fractals]), 2),
                    "first_date": top_fractals[0]['trade_date'],
                    "last_date": top_fractals[-1]['trade_date']
                }
            
            if bottom_fractals:
                result['bottom_fractal_stats'] = {
                    "highest_price": max(f['price'] for f in bottom_fractals),
                    "lowest_price": min(f['price'] for f in bottom_fractals),
                    "average_price": round(np.mean([f['price'] for f in bottom_fractals]), 2),
                    "first_date": bottom_fractals[0]['trade_date'],
                    "last_date": bottom_fractals[-1]['trade_date']
                }
            
            return result
            
        except Exception as e:
            return {
                "success": False,
                "error": f"识别分型失败: {str(e)}"
            }
    
    def get_fractal_summary(self, fractal_result: dict) -> dict:
        """
        获取分型分析的摘要信息
        
        Args:
            fractal_result: identify_fractals() 返回的结果
            
        Returns:
            摘要信息
        """
        if not fractal_result.get('success'):
            return {
                "success": False,
                "error": "分型结果无效"
            }
        
        summary = {
            "success": True,
            "total_klines": fractal_result['total_klines'],
            "top_fractals_count": fractal_result['top_fractals_count'],
            "bottom_fractals_count": fractal_result['bottom_fractals_count'],
            "fractal_ratio": round(
                (fractal_result['top_fractals_count'] + fractal_result['bottom_fractals_count']) 
                / fractal_result['total_klines'] * 100, 2
            ) if fractal_result['total_klines'] > 0 else 0
        }
        
        # 添加最近的5个分型
        if fractal_result['top_fractals']:
            summary['recent_tops'] = fractal_result['top_fractals'][-5:]
        
        if fractal_result['bottom_fractals']:
            summary['recent_bottoms'] = fractal_result['bottom_fractals'][-5:]
        
        return summary
    
    def visualize_fractals(
        self,
        df: pd.DataFrame,
        fractal_result: dict,
        output_path: str = "fractal_chart.png"
    ) -> dict:
        """
        可视化分型（在K线图上标注顶分型和底分型）
        
        Args:
            df: 原始K线数据
            fractal_result: 分型识别结果
            output_path: 输出图片路径
            
        Returns:
            可视化结果
        """
        try:
            import matplotlib.pyplot as plt
            import matplotlib.dates as mdates
            
            # 创建图表
            fig, ax = plt.subplots(figsize=(16, 8))
            
            # 绘制K线图（简化版，使用收盘价折线）
            dates = pd.to_datetime(df['trade_date'])
            closes = df['close'] if 'close' in df.columns else df['high']
            
            ax.plot(dates, closes, 'b-', linewidth=1, label='收盘价', alpha=0.5)
            
            # 标注顶分型
            if fractal_result['top_fractals']:
                top_dates = [pd.to_datetime(f['trade_date']) for f in fractal_result['top_fractals']]
                top_prices = [f['price'] for f in fractal_result['top_fractals']]
                ax.scatter(top_dates, top_prices, c='red', marker='v', s=100, 
                          label=f'顶分型 ({len(top_dates)}个)', zorder=5)
                
                # 添加价格标签（只显示部分，避免重叠）
                for i, (date, price) in enumerate(zip(top_dates, top_prices)):
                    if i % 3 == 0:  # 每3个显示一个标签
                        ax.annotate(f'{price:.2f}', (date, price), 
                                  textcoords="offset points", xytext=(0, 10), 
                                  ha='center', fontsize=8, color='red')
            
            # 标注底分型
            if fractal_result['bottom_fractals']:
                bottom_dates = [pd.to_datetime(f['trade_date']) for f in fractal_result['bottom_fractals']]
                bottom_prices = [f['price'] for f in fractal_result['bottom_fractals']]
                ax.scatter(bottom_dates, bottom_prices, c='green', marker='^', s=100, 
                          label=f'底分型 ({len(bottom_dates)}个)', zorder=5)
                
                # 添加价格标签
                for i, (date, price) in enumerate(zip(bottom_dates, bottom_prices)):
                    if i % 3 == 0:
                        ax.annotate(f'{price:.2f}', (date, price), 
                                  textcoords="offset points", xytext=(0, -15), 
                                  ha='center', fontsize=8, color='green')
            
            # 设置图表属性
            ax.set_title('缠论分型分析图', fontsize=14, fontweight='bold')
            ax.set_xlabel('日期', fontsize=12)
            ax.set_ylabel('价格', fontsize=12)
            ax.legend(loc='best', fontsize=10)
            ax.grid(True, alpha=0.3)
            
            # 格式化日期轴
            ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
            ax.xaxis.set_major_locator(mdates.MonthLocator())
            plt.xticks(rotation=45)
            
            plt.tight_layout()
            plt.savefig(output_path, dpi=150, bbox_inches='tight')
            plt.close()
            
            return {
                "success": True,
                "output_path": output_path,
                "message": f"分型图已保存到: {output_path}"
            }
            
        except ImportError:
            return {
                "success": False,
                "error": "缺少 matplotlib 依赖，请安装: pip install matplotlib"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"可视化失败: {str(e)}"
            }
    
    def _combine_klines(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        K线合并处理（简化版）
        将包含关系的K线进行合并
        
        Args:
            df: K线数据
            
        Returns:
            合并后的K线数据
        """
        if len(df) < 3:
            return df
        
        data = df.copy()
        combined = [data.iloc[0].to_dict()]
        
        for i in range(1, len(data)):
            prev = combined[-1]
            curr = data.iloc[i].to_dict()
            
            # 检查是否有包含关系
            has_containment = (
                (curr['high'] <= prev['high'] and curr['low'] >= prev['low']) or
                (curr['high'] >= prev['high'] and curr['low'] <= prev['low'])
            )
            
            if has_containment:
                # 合并K线
                if len(combined) >= 2:
                    # 判断趋势方向
                    prev_prev = combined[-2]
                    is_up_trend = prev['high'] > prev_prev['high']
                    
                    if is_up_trend:
                        # 上升趋势取高高
                        combined[-1]['high'] = max(prev['high'], curr['high'])
                        combined[-1]['low'] = max(prev['low'], curr['low'])
                    else:
                        # 下降趋势取低低
                        combined[-1]['high'] = min(prev['high'], curr['high'])
                        combined[-1]['low'] = min(prev['low'], curr['low'])
                else:
                    combined[-1]['high'] = max(prev['high'], curr['high'])
                    combined[-1]['low'] = min(prev['low'], curr['low'])
            else:
                combined.append(curr)
        
        return pd.DataFrame(combined)
    
    def get_skill_info(self) -> dict:
        """获取技能信息"""
        return {
            "name": "fractal_analysis",
            "description": "缠论分型分析 - 识别K线图中的顶分型和底分型",
            "functions": {
                "identify_fractals": {
                    "description": "识别日线数据中的顶分型和底分型",
                    "parameters": {
                        "df": {
                            "type": "DataFrame",
                            "description": "包含OHLC数据的DataFrame"
                        },
                        "include_kline_combine": {
                            "type": "boolean",
                            "description": "是否包含K线合并处理"
                        }
                    }
                },
                "visualize_fractals": {
                    "description": "可视化分型（在K线图上标注）",
                    "parameters": {
                        "df": {
                            "type": "DataFrame",
                            "description": "原始K线数据"
                        },
                        "fractal_result": {
                            "type": "dict",
                            "description": "分型识别结果"
                        },
                        "output_path": {
                            "type": "string",
                            "description": "输出图片路径"
                        }
                    }
                }
            }
        }
