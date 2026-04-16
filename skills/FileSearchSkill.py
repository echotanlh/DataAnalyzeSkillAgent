import os
import fnmatch
from typing import List, Dict
from datetime import datetime


class FileSearchSkill:
    """文件查找技能 - 通过文件名查找文件完整路径"""
    
    def __init__(self):
        pass
    
    def search_file_by_name(self, filename: str, search_dir: str = None, 
                           recursive: bool = True, case_sensitive: bool = False,
                           max_results: int = 50) -> dict:
        """
        通过文件名查找文件
        
        Args:
            filename: 要查找的文件名（支持通配符 * 和 ?）
            search_dir: 搜索目录，默认为当前工作目录
            recursive: 是否递归搜索子目录
            case_sensitive: 是否区分大小写
            max_results: 最大返回结果数量
            
        Returns:
            包含查找结果的字典
        """
        try:
            # 确定搜索目录
            if not search_dir:
                search_dir = os.getcwd()
            
            if not os.path.exists(search_dir):
                return {
                    "success": False,
                    "error": f"搜索目录不存在: {search_dir}"
                }
            
            if not os.path.isdir(search_dir):
                return {
                    "success": False,
                    "error": f"路径不是目录: {search_dir}"
                }
            
            # 执行搜索
            results = []
            searched_dirs = 0
            searched_files = 0
            
            if recursive:
                # 递归搜索
                for root, dirs, files in os.walk(search_dir):
                    searched_dirs += 1
                    
                    # 限制搜索深度（可选）
                    depth = root[len(search_dir):].count(os.sep)
                    if depth > 10:  # 限制最大深度为10层
                        dirs.clear()
                        continue
                    
                    for file in files:
                        searched_files += 1
                        
                        # 匹配文件名
                        if self._match_filename(file, filename, case_sensitive):
                            file_path = os.path.join(root, file)
                            file_info = self._get_file_info(file_path)
                            results.append(file_info)
                            
                            # 检查是否达到最大结果数
                            if len(results) >= max_results:
                                break
                    
                    if len(results) >= max_results:
                        break
            else:
                # 仅搜索当前目录
                searched_dirs = 1
                try:
                    files = os.listdir(search_dir)
                    for file in files:
                        searched_files += 1
                        file_path = os.path.join(search_dir, file)
                        
                        if os.path.isfile(file_path) and self._match_filename(file, filename, case_sensitive):
                            file_info = self._get_file_info(file_path)
                            results.append(file_info)
                            
                            if len(results) >= max_results:
                                break
                except PermissionError:
                    pass
            
            # 构建返回结果
            if results:
                return {
                    "success": True,
                    "filename_pattern": filename,
                    "search_directory": os.path.abspath(search_dir),
                    "recursive": recursive,
                    "case_sensitive": case_sensitive,
                    "total_found": len(results),
                    "searched_dirs": searched_dirs,
                    "searched_files": searched_files,
                    "results": results,
                    "message": f"找到 {len(results)} 个匹配的文件"
                }
            else:
                return {
                    "success": True,
                    "filename_pattern": filename,
                    "search_directory": os.path.abspath(search_dir),
                    "recursive": recursive,
                    "total_found": 0,
                    "searched_dirs": searched_dirs,
                    "searched_files": searched_files,
                    "results": [],
                    "message": f"未找到匹配的文件: {filename}"
                }
                
        except Exception as e:
            return {
                "success": False,
                "error": f"文件搜索失败: {str(e)}"
            }
    
    def search_files_by_extension(self, extension: str, search_dir: str = None,
                                 recursive: bool = True, max_results: int = 50) -> dict:
        """
        通过扩展名查找文件
        
        Args:
            extension: 文件扩展名（例如：.txt, .py, .csv）
            search_dir: 搜索目录
            recursive: 是否递归搜索
            max_results: 最大返回结果数量
            
        Returns:
            包含查找结果的字典
        """
        try:
            # 确保扩展名以 . 开头
            if not extension.startswith('.'):
                extension = '.' + extension
            
            return self.search_file_by_name(
                filename=f"*{extension}",
                search_dir=search_dir,
                recursive=recursive,
                max_results=max_results
            )
            
        except Exception as e:
            return {
                "success": False,
                "error": f"按扩展名搜索失败: {str(e)}"
            }
    
    def search_recent_files(self, search_dir: str = None, hours: int = 24,
                           max_results: int = 20) -> dict:
        """
        查找最近修改的文件
        
        Args:
            search_dir: 搜索目录
            hours: 最近多少小时内的文件
            max_results: 最大返回结果数量
            
        Returns:
            包含查找结果的字典
        """
        try:
            if not search_dir:
                search_dir = os.getcwd()
            
            if not os.path.exists(search_dir):
                return {
                    "success": False,
                    "error": f"搜索目录不存在: {search_dir}"
                }
            
            import time
            cutoff_time = time.time() - (hours * 3600)
            
            results = []
            
            for root, dirs, files in os.walk(search_dir):
                # 限制搜索深度
                depth = root[len(search_dir):].count(os.sep)
                if depth > 5:
                    dirs.clear()
                    continue
                
                for file in files:
                    file_path = os.path.join(root, file)
                    
                    try:
                        mod_time = os.path.getmtime(file_path)
                        if mod_time >= cutoff_time:
                            file_info = self._get_file_info(file_path)
                            file_info['modified_hours_ago'] = round((time.time() - mod_time) / 3600, 2)
                            results.append(file_info)
                    except (OSError, PermissionError):
                        continue
                
                if len(results) >= max_results:
                    break
            
            # 按修改时间排序（最新的在前）
            results.sort(key=lambda x: x.get('modified_timestamp', 0), reverse=True)
            results = results[:max_results]
            
            return {
                "success": True,
                "search_directory": os.path.abspath(search_dir),
                "hours": hours,
                "total_found": len(results),
                "results": results,
                "message": f"找到 {len(results)} 个最近修改的文件（{hours}小时内）"
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": f"搜索最近文件失败: {str(e)}"
            }
    
    def get_file_info(self, file_path: str) -> dict:
        """
        获取单个文件的详细信息
        
        Args:
            file_path: 文件路径
            
        Returns:
            文件信息字典
        """
        try:
            if not os.path.exists(file_path):
                return {
                    "success": False,
                    "error": f"文件不存在: {file_path}"
                }
            
            if not os.path.isfile(file_path):
                return {
                    "success": False,
                    "error": f"路径不是文件: {file_path}"
                }
            
            file_info = self._get_file_info(file_path)
            file_info['success'] = True
            
            return file_info
            
        except Exception as e:
            return {
                "success": False,
                "error": f"获取文件信息失败: {str(e)}"
            }
    
    def _match_filename(self, filename: str, pattern: str, case_sensitive: bool) -> bool:
        """
        匹配文件名
        
        Args:
            filename: 实际文件名
            pattern: 匹配模式（支持通配符）
            case_sensitive: 是否区分大小写
            
        Returns:
            是否匹配
        """
        if case_sensitive:
            return fnmatch.fnmatch(filename, pattern)
        else:
            return fnmatch.fnmatch(filename.lower(), pattern.lower())
    
    def _get_file_info(self, file_path: str) -> dict:
        """
        获取文件详细信息（内部方法）
        
        Args:
            file_path: 文件路径
            
        Returns:
            文件信息字典
        """
        try:
            stat = os.stat(file_path)
            
            # 获取文件大小
            size_bytes = stat.st_size
            if size_bytes < 1024:
                size_str = f"{size_bytes} B"
            elif size_bytes < 1024 * 1024:
                size_str = f"{size_bytes / 1024:.2f} KB"
            elif size_bytes < 1024 * 1024 * 1024:
                size_str = f"{size_bytes / (1024 * 1024):.2f} MB"
            else:
                size_str = f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"
            
            # 获取文件扩展名
            _, ext = os.path.splitext(file_path)
            
            return {
                "filename": os.path.basename(file_path),
                "full_path": os.path.abspath(file_path),
                "directory": os.path.dirname(os.path.abspath(file_path)),
                "extension": ext,
                "size_bytes": size_bytes,
                "size_formatted": size_str,
                "modified_timestamp": stat.st_mtime,
                "modified_time": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                "created_timestamp": stat.st_ctime,
                "created_time": datetime.fromtimestamp(stat.st_ctime).isoformat()
            }
            
        except Exception as e:
            return {
                "filename": os.path.basename(file_path),
                "full_path": os.path.abspath(file_path),
                "error": f"获取详细信息失败: {str(e)}"
            }
    
    def get_skill_info(self) -> dict:
        """获取技能信息"""
        return {
            "name": "file_search",
            "description": "文件查找技能，可以通过文件名、扩展名等条件查找文件并返回完整路径",
            "functions": {
                "search_file_by_name": {
                    "description": "通过文件名查找文件（支持通配符）",
                    "parameters": {
                        "filename": {
                            "type": "string",
                            "description": "要查找的文件名，支持通配符 * 和 ?，例如：*.txt, report_*.csv"
                        },
                        "search_dir": {
                            "type": "string",
                            "description": "搜索目录，默认为当前工作目录"
                        },
                        "recursive": {
                            "type": "boolean",
                            "description": "是否递归搜索子目录，默认true"
                        },
                        "case_sensitive": {
                            "type": "boolean",
                            "description": "是否区分大小写，默认false"
                        },
                        "max_results": {
                            "type": "number",
                            "description": "最大返回结果数量，默认50"
                        }
                    }
                },
                "search_files_by_extension": {
                    "description": "通过扩展名查找文件",
                    "parameters": {
                        "extension": {
                            "type": "string",
                            "description": "文件扩展名，例如：txt, py, csv"
                        },
                        "search_dir": {
                            "type": "string",
                            "description": "搜索目录"
                        },
                        "recursive": {
                            "type": "boolean",
                            "description": "是否递归搜索"
                        },
                        "max_results": {
                            "type": "number",
                            "description": "最大返回结果数量"
                        }
                    }
                },
                "search_recent_files": {
                    "description": "查找最近修改的文件",
                    "parameters": {
                        "search_dir": {
                            "type": "string",
                            "description": "搜索目录"
                        },
                        "hours": {
                            "type": "number",
                            "description": "最近多少小时内的文件，默认24"
                        },
                        "max_results": {
                            "type": "number",
                            "description": "最大返回结果数量，默认20"
                        }
                    }
                },
                "get_file_info": {
                    "description": "获取单个文件的详细信息",
                    "parameters": {
                        "file_path": {
                            "type": "string",
                            "description": "文件路径"
                        }
                    }
                }
            }
        }
