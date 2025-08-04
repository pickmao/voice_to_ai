# deepseek_mcp_client.py
import asyncio
import os
from dotenv import load_dotenv
from fastmcp import Client
from langchain_deepseek import ChatDeepSeek

# 加载环境变量
load_dotenv()

# 创建DeepSeek LLM实例
llm = ChatDeepSeek(
    model="deepseek-chat",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    api_key=os.getenv("deepseekkey"),
)

class DeepSeekMCPClient:
    def __init__(self, server_path="my_server.py"):
        self.client = Client(server_path)
        self.llm = llm
    
    async def call_greet_tool(self, name: str):
        """调用greet工具"""
        async with self.client:
            result = await self.client.call_tool("greet", {"name": name})
            return result
    
    async def chat_with_llm(self, message: str):
        """与DeepSeek LLM进行对话"""
        try:
            response = self.llm.invoke(message)
            return response.content
        except Exception as e:
            return f"对话失败: {str(e)}"
    
    async def process_with_llm_and_tools(self, user_input: str):
        """结合LLM和MCP工具的处理流程"""
        print(f"用户输入: {user_input}")
        
        # 首先使用LLM分析用户输入
        analysis_prompt = f"""
        分析以下用户输入，判断是否需要调用MCP工具：
        用户输入: {user_input}
        
        如果用户想要问候或打招呼，回复 'GREET'
        如果是其他类型的对话，回复 'CHAT'
        请只回复 GREET 或 CHAT
        """
        
        llm_decision = self.llm.invoke(analysis_prompt).content.strip()
        print(f"LLM决策: {llm_decision}")
        
        if llm_decision == "GREET":
            # 提取名字
            name_extraction_prompt = f"""
            从以下用户输入中提取名字：
            用户输入: {user_input}
            
            如果包含名字，只回复名字
            如果没有明确的名字，回复 'World'
            """
            name = self.llm.invoke(name_extraction_prompt).content.strip()
            print(f"提取的名字: {name}")
            
            # 调用MCP工具
            tool_result = await self.call_greet_tool(name)
            print(f"MCP工具结果: {tool_result}")
            
            # 使用LLM优化工具结果
            enhancement_prompt = f"""
            基于以下MCP工具的结果，生成一个更友好的回复：
            工具结果: {tool_result}
            
            请生成一个更自然、友好的回复。
            """
            enhanced_response = self.llm.invoke(enhancement_prompt).content
            return enhanced_response
            
        else:
            # 直接与LLM对话
            return await self.chat_with_llm(user_input)

async def main():
    """主函数"""
    client = DeepSeekMCPClient()
    
    print("🤖 DeepSeek MCP 客户端启动")
    print("=" * 50)
    
    # 测试用例
    test_cases = [
        "你好，我叫张三",
        "Hello, I'm John",
        "请介绍一下人工智能",
        "你好，世界",
        "什么是机器学习？"
    ]
    
    for i, test_input in enumerate(test_cases, 1):
        print(f"\n📝 测试 {i}: {test_input}")
        print("-" * 30)
        
        try:
            result = await client.process_with_llm_and_tools(test_input)
            print(f"✅ 结果: {result}")
        except Exception as e:
            print(f"❌ 错误: {str(e)}")
        
        print("-" * 30)
    
    print("\n🎉 所有测试完成！")

if __name__ == "__main__":
    asyncio.run(main()) 