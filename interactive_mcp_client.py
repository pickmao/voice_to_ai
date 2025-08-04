# interactive_mcp_client.py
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

class InteractiveMCPClient:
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
    
    async def process_input(self, user_input: str):
        """处理用户输入"""
        print(f"\n🔍 分析用户输入: {user_input}")
        
        # 使用LLM分析输入类型
        analysis_prompt = f"""
        分析以下用户输入，判断用户意图：
        用户输入: {user_input}
        
        如果用户想要问候、打招呼或介绍自己，回复 'GREET'
        如果是询问、讨论或其他对话，回复 'CHAT'
        请只回复 GREET 或 CHAT
        """
        
        try:
            llm_decision = self.llm.invoke(analysis_prompt).content.strip()
            print(f"🤖 LLM分析结果: {llm_decision}")
            
            if llm_decision == "GREET":
                print("📞 检测到问候意图，调用MCP工具...")
                
                # 提取名字
                name_prompt = f"""
                从以下用户输入中提取名字：
                用户输入: {user_input}
                
                如果包含明确的名字，只回复名字
                如果没有明确的名字，回复 'World'
                请只回复名字，不要其他内容
                """
                name = self.llm.invoke(name_prompt).content.strip()
                print(f"👤 提取的名字: {name}")
                
                # 调用MCP工具
                tool_result = await self.call_greet_tool(name)
                print(f"🔧 MCP工具结果: {tool_result}")
                
                # 使用LLM优化回复
                enhancement_prompt = f"""
                基于以下MCP工具的结果，生成一个更自然友好的回复：
                工具结果: {tool_result}
                
                请生成一个更温暖、更个性化的回复。
                """
                enhanced_response = self.llm.invoke(enhancement_prompt).content
                return enhanced_response
                
            else:
                print("💬 检测到对话意图，直接与LLM对话...")
                return await self.chat_with_llm(user_input)
                
        except Exception as e:
            print(f"❌ 处理过程中出错: {str(e)}")
            return f"抱歉，处理您的请求时出现了错误: {str(e)}"

async def main():
    """交互式主函数"""
    client = InteractiveMCPClient()
    
    print("🤖 DeepSeek MCP 交互式客户端")
    print("=" * 50)
    print("💡 使用说明:")
    print("  - 输入问候语（如：你好，我叫张三）会调用MCP工具")
    print("  - 输入其他内容会直接与DeepSeek LLM对话")
    print("  - 输入 'quit' 或 'exit' 退出程序")
    print("=" * 50)
    
    while True:
        try:
            user_input = input("\n💭 请输入您的问题: ").strip()
            
            if user_input.lower() in ['quit', 'exit', '退出']:
                print("👋 再见！")
                break
            
            if not user_input:
                print("⚠️  请输入有效内容")
                continue
            
            # 处理用户输入
            result = await client.process_input(user_input)
            print(f"\n✅ 回复: {result}")
            
        except KeyboardInterrupt:
            print("\n👋 程序被中断，再见！")
            break
        except Exception as e:
            print(f"❌ 发生错误: {str(e)}")

if __name__ == "__main__":
    asyncio.run(main()) 