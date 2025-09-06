#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文本分析工具
提供文本处理和分析功能的示例工具
"""

from typing import Dict, List, Any
from .base_tool import BaseTool
import re

class TextAnalyzer(BaseTool):
    """文本分析工具
    
    提供基础的文本分析功能，如词频统计、关键词提取等
    """
    
    def __init__(self):
        super().__init__(
            name="TextAnalyzer",
            description="文本分析工具，提供词频统计、关键词提取等功能"
        )
    
    def execute(self, text: str, analysis_type: str = "word_count") -> Any:
        """执行文本分析
        
        Args:
            text (str): 要分析的文本
            analysis_type (str): 分析类型，支持 'word_count', 'char_count', 'keywords'
            
        Returns:
            Any: 分析结果
        """
        if not self.validate_input(text, analysis_type=analysis_type):
            raise ValueError("输入参数无效")
        
        if analysis_type == "word_count":
            return self._count_words(text)
        elif analysis_type == "char_count":
            return self._count_characters(text)
        elif analysis_type == "keywords":
            return self._extract_keywords(text)
        else:
            raise ValueError(f"不支持的分析类型: {analysis_type}")
    
    def validate_input(self, text: str, **kwargs) -> bool:
        """验证输入参数
        
        Args:
            text (str): 文本内容
            **kwargs: 其他参数
            
        Returns:
            bool: 验证是否通过
        """
        if not isinstance(text, str) or not text.strip():
            return False
        
        analysis_type = kwargs.get("analysis_type", "word_count")
        valid_types = ["word_count", "char_count", "keywords"]
        
        return analysis_type in valid_types
    
    def _count_words(self, text: str) -> Dict[str, int]:
        """统计词频
        
        Args:
            text (str): 文本内容
            
        Returns:
            Dict[str, int]: 词频统计结果
        """
        # 简单的词频统计（仅作示例）
        words = re.findall(r'\b\w+\b', text.lower())
        word_count = {}
        
        for word in words:
            word_count[word] = word_count.get(word, 0) + 1
        
        # 按频率排序
        sorted_words = dict(sorted(word_count.items(), key=lambda x: x[1], reverse=True))
        
        return {
            "total_words": len(words),
            "unique_words": len(word_count),
            "word_frequency": sorted_words
        }
    
    def _count_characters(self, text: str) -> Dict[str, int]:
        """统计字符数
        
        Args:
            text (str): 文本内容
            
        Returns:
            Dict[str, int]: 字符统计结果
        """
        return {
            "total_characters": len(text),
            "characters_no_spaces": len(text.replace(" ", "")),
            "lines": len(text.split("\n")),
            "paragraphs": len([p for p in text.split("\n\n") if p.strip()])
        }
    
    def _extract_keywords(self, text: str, top_n: int = 10) -> List[str]:
        """提取关键词（简单实现）
        
        Args:
            text (str): 文本内容
            top_n (int): 返回前N个关键词
            
        Returns:
            List[str]: 关键词列表
        """
        # 简单的关键词提取（仅作示例）
        words = re.findall(r'\b\w+\b', text.lower())
        
        # 过滤常见停用词（简化版）
        stop_words = {"the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by", "是", "的", "了", "在", "有", "和", "与", "或"}
        
        filtered_words = [word for word in words if word not in stop_words and len(word) > 2]
        
        # 统计词频
        word_count = {}
        for word in filtered_words:
            word_count[word] = word_count.get(word, 0) + 1
        
        # 返回频率最高的关键词
        sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
        
        return [word for word, count in sorted_words[:top_n]]