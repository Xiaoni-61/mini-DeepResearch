from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
import os
from datetime import datetime
from dotenv import load_dotenv
from prompts import ResearchPrompts

# 加载环境变量
load_dotenv()

# 定义状态类型
class ResearchState(TypedDict):
    question: str
    research_plan: str
    findings: str
    final_answer: str
    step_count: int

# 初始化火山引擎 LLM
llm = ChatOpenAI(
    model=os.getenv("ARK_MODEL", "doubao-seed-1-6-flash-250715"),
    temperature=float(os.getenv("TEMPERATURE", "0.7")),
    api_key=os.getenv("ARK_API_KEY"),
    base_url=os.getenv("ARK_BASE_URL", "https://ark.cn-beijing.volces.com/api/v3")
)

def create_research_plan(state: ResearchState) -> ResearchState:
    """创建研究计划"""
    print("📋 正在创建研究计划...")
    
    messages = [
        SystemMessage(content=ResearchPrompts.PLAN_SYSTEM_PROMPT),
        HumanMessage(content=ResearchPrompts.PLAN_USER_TEMPLATE.format(
            question=state['question']
        ))
    ]
    
    response = llm.invoke(messages)
    
    return {
        **state,
        "research_plan": response.content,
        "step_count": state.get("step_count", 0) + 1
    }

def conduct_research(state: ResearchState) -> ResearchState:
    """执行研究"""
    print("🔍 正在执行研究...")
    
    messages = [
        SystemMessage(content=ResearchPrompts.RESEARCH_SYSTEM_PROMPT),
        HumanMessage(content=ResearchPrompts.RESEARCH_USER_TEMPLATE.format(
            question=state['question'],
            research_plan=state['research_plan']
        ))
    ]
    
    response = llm.invoke(messages)
    
    return {
        **state,
        "findings": response.content,
        "step_count": state.get("step_count", 0) + 1
    }

def synthesize_answer(state: ResearchState) -> ResearchState:
    """综合答案"""
    print("📝 正在综合最终答案...")
    
    messages = [
        SystemMessage(content=ResearchPrompts.SYNTHESIZE_SYSTEM_PROMPT),
        HumanMessage(content=ResearchPrompts.SYNTHESIZE_USER_TEMPLATE.format(
            question=state['question'],
            research_plan=state['research_plan'],
            findings=state['findings']
        ))
    ]
    
    response = llm.invoke(messages)
    
    return {
        **state,
        "final_answer": response.content,
        "step_count": state.get("step_count", 0) + 1
    }

def create_research_graph():
    """创建研究工作流图"""
    # 创建状态图
    workflow = StateGraph(ResearchState)
    
    # 添加节点
    workflow.add_node("plan", create_research_plan)
    workflow.add_node("research", conduct_research)
    workflow.add_node("synthesize", synthesize_answer)
    
    # 设置入口点
    workflow.set_entry_point("plan")
    
    # 添加边
    workflow.add_edge("plan", "research")
    workflow.add_edge("research", "synthesize")
    workflow.add_edge("synthesize", END)
    
    # 编译图
    return workflow.compile()

class ResearchAgent:
    """研究代理类"""
    
    def __init__(self):
        self.graph = create_research_graph()
    
    def research(self, question: str) -> dict:
        """执行研究流程"""
        print(f"🚀 开始研究问题: {question}")
        print("=" * 50)
        
        initial_state = {
            "question": question,
            "research_plan": "",
            "findings": "",
            "final_answer": "",
            "step_count": 0
        }
        
        # 执行工作流
        result = self.graph.invoke(initial_state)
        
        print("=" * 50)
        print("✅ 研究完成!")
        
        return result
    
    def save_result(self, result: dict) -> str:
        """保存研究结果到markdown文件"""
        # 确保save文件夹存在
        save_dir = "save"
        if not os.path.exists(save_dir):
            os.makedirs(save_dir)
        
        # 生成文件名：时间戳_问题关键词.md
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # 提取问题的前20个字符作为关键词，去除特殊字符
        question_key = result['question'][:20].replace("?", "").replace("？", "").replace(" ", "_").replace(":", "").replace("：", "")
        filename = f"{timestamp}_{question_key}.md"
        filepath = os.path.join(save_dir, filename)
        
        # 生成markdown内容
        markdown_content = f"""# 研究报告

## 📋 基本信息
- **研究时间**: {datetime.now().strftime("%Y年%m月%d日 %H:%M:%S")}
- **执行步骤数**: {result['step_count']}

## ❓ 研究问题
{result['question']}

## 📋 研究计划
{result['research_plan']}

## 🔍 研究发现
{result['findings']}

## 📝 最终答案
{result['final_answer']}

---
*本报告由 Mini DeepResearch 自动生成*
"""
        
        # 写入文件
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        return filepath
    
    def print_result(self, result: dict):
        """打印研究结果并保存到文件"""
        print("\n📊 研究结果:")
        print("=" * 50)
        print(f"❓ 问题: {result['question']}")
        print(f"\n📋 研究计划:\n{result['research_plan']}")
        print(f"\n🔍 研究发现:\n{result['findings']}")
        print(f"\n📝 最终答案:\n{result['final_answer']}")
        print(f"\n📈 执行步骤数: {result['step_count']}")
        
        # 保存结果到文件
        try:
            filepath = self.save_result(result)
            print(f"\n💾 研究结果已保存到: {filepath}")
        except Exception as e:
            print(f"\n❌ 保存文件时出错: {e}")