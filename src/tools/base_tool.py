#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
基础工具类
定义所有工具的基础接口和通用功能
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

class BaseTool(ABC):
    """所有工具的基础类"""
    
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
    
    @abstractmethod
    def execute(self, *args, **kwargs) -> Any:
        """执行工具功能
        
        Args:
            *args: 位置参数
            **kwargs: 关键字参数
            
        Returns:
            Any: 工具执行结果
        """
        pass
    
    def validate_input(self, *args, **kwargs) -> bool:
        """验证输入参数
        
        Args:
            *args: 位置参数
            **kwargs: 关键字参数
            
        Returns:
            bool: 验证是否通过
        """
        return True
    
    def get_info(self) -> Dict[str, str]:
        """获取工具信息
        
        Returns:
            Dict[str, str]: 包含工具名称和描述的字典
        """
        return {
            "name": self.name,
            "description": self.description
        }
    
    def __str__(self) -> str:
        return f"{self.name}: {self.description}"
    
    def __repr__(self) -> str:
        return f"BaseTool(name='{self.name}', description='{self.description}')"