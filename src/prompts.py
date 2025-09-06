#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
研究代理的提示词模板
包含所有系统提示词和用户提示词模板
"""

class ResearchPrompts:
    """文本研究模式的提示词"""
    
    # 系统提示词
    PLAN_SYSTEM_PROMPT = "你是一个专业的研究助手。请为给定的问题创建一个详细且可执行的研究计划。"
    
    RESEARCH_SYSTEM_PROMPT = "你是一个资深的研究专家。基于研究计划，提供深入、准确的研究发现和相关信息。"
    
    SYNTHESIZE_SYSTEM_PROMPT = "你是一个专业的分析师。基于研究计划和发现，提供一个逻辑清晰、结构完整的综合答案。"
    
    # 用户提示词模板
    PLAN_USER_TEMPLATE = """问题: {question}

请为这个问题创建一个详细的研究计划，包括：
1. 研究的主要方向和重点
2. 需要收集的信息类型
3. 分析的关键维度
4. 预期的研究步骤

请确保计划具体可行，能够全面回答问题。"""
    
    RESEARCH_USER_TEMPLATE = """问题: {question}

研究计划: {research_plan}

请基于上述研究计划，提供详细的研究发现，包括：
- 相关的事实和数据
- 重要的观点和理论
- 案例和实例
- 趋势和发展方向

请确保信息准确、全面且有价值。"""
    
    SYNTHESIZE_USER_TEMPLATE = """问题: {question}

研究计划: {research_plan}

研究发现: {findings}

请基于以上信息，提供一个综合的最终答案，要求：
1. 直接回答原始问题
2. 逻辑结构清晰
3. 包含关键要点和结论
4. 提供实用的见解或建议
5. 语言简洁明了

请确保答案完整、准确且有价值。"""

class ToolPrompts:
    """工具相关的提示词（为未来扩展预留）"""
    
    # 搜索工具提示词
    SEARCH_SYSTEM_PROMPT = "你是一个搜索专家，能够生成高质量的搜索查询。"
    
    # 分析工具提示词
    ANALYSIS_SYSTEM_PROMPT = "你是一个数据分析专家，能够从复杂信息中提取关键洞察。"
    
    # 验证工具提示词
    VALIDATION_SYSTEM_PROMPT = "你是一个事实核查专家，能够验证信息的准确性和可靠性。"

class CommonPrompts:
    """通用提示词"""
    
    # 错误处理
    ERROR_HANDLING = "如果遇到不确定的信息，请明确说明并提供可能的替代方案。"
    
    # 质量要求
    QUALITY_REQUIREMENTS = "请确保回答准确、客观、有用，避免偏见和不实信息。"
    
    # 格式要求
    FORMAT_REQUIREMENTS = "请使用清晰的结构和适当的格式，便于阅读和理解。"