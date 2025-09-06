#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单的 langGraph 研究代理示例
支持火山引擎模型和多模态功能
使用 uv 管理依赖
"""

import sys
import os
from pathlib import Path

# 添加 src 目录到 Python 路径
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from research_agent import ResearchAgent

def main():
    """主函数"""
    print("🔬 Mini DeepResearch - 文本研究代理")
    print("=" * 50)
    
    # 检查 API 密钥
    if not os.getenv("ARK_API_KEY"):
        print("❌ 错误: 请设置 ARK_API_KEY 环境变量")
        print("💡 提示: 复制 .env.example 为 .env 并填入你的火山引擎 API 密钥")
        return
    
    try:
        # 初始化研究代理
        agent = ResearchAgent()
        
        # 预设问题
        questions = [
            "什么是人工智能的未来发展趋势？",
            "Python 在数据科学中的优势是什么？",
            "如何提高团队协作效率？",
            "区块链技术在金融领域的应用前景如何？",
            "可持续发展与绿色技术的关系是什么？"
        ]
        
        print("\n请选择一个问题进行研究:")
        for i, q in enumerate(questions, 1):
            print(f"{i}. {q}")
        print(f"{len(questions) + 1}. 输入自定义问题")
        
        choice = input(f"\n请输入选择 (1-{len(questions) + 1}): ").strip()
        
        # 处理用户选择
        if choice.isdigit() and 1 <= int(choice) <= len(questions):
            question = questions[int(choice) - 1]
        elif choice == str(len(questions) + 1):
            question = input("请输入你的问题: ").strip()
            if not question:
                print("❌ 问题不能为空")
                return
        else:
            print("❌ 无效选择")
            return
        
        # 执行研究
        print(f"\n🚀 开始研究问题: {question}")
        result = agent.research(question)
        agent.print_result(result)
        
    except KeyboardInterrupt:
        print("\n👋 程序已退出")
    except Exception as e:
        print(f"❌ 发生错误: {e}")

if __name__ == "__main__":
    main()