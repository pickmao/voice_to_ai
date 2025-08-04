import os
from dotenv import load_dotenv
from langchain_deepseek import ChatDeepSeek

# 加载.env文件中的环境变量
load_dotenv()

# 从环境变量获取DeepSeek API key
deepseek_api_key = os.getenv("deepseekkey")

llm = ChatDeepSeek(
    model="deepseek-chat",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    api_key=deepseek_api_key,
    # other params...
)

# 测试函数
def test_api_key():
    """测试API key是否正确设置"""
    if not deepseek_api_key:
        print("❌ 错误: 未找到DEEPSEEK_API_KEY环境变量")
        print("请确保在.env文件中设置了DEEPSEEK_API_KEY")
        return False
    elif deepseek_api_key == "your_deepseek_api_key_here":
        print("❌ 错误: 请将.env文件中的API key替换为真实的DeepSeek API key")
        return False
    else:
        print("✅ API key已正确设置")
        return True

def test_model_connection():
    """测试与DeepSeek模型的连接"""
    try:
        # 简单的测试消息
        test_message = "你好，请回复'连接成功'"
        response = llm.invoke(test_message)
        print("✅ 模型连接测试成功")
        print(f"模型回复: {response.content}")
        return True
    except Exception as e:
        print(f"❌ 模型连接测试失败: {str(e)}")
        return False

def test_simple_conversation():
    """测试简单对话功能"""
    try:
        messages = [
            {"role": "user", "content": "请用中文回答：1+1等于几？"}
        ]
        response = llm.invoke(messages)
        print("✅ 对话测试成功")
        print(f"用户: 1+1等于几？")
        print(f"AI: {response.content}")
        return True
    except Exception as e:
        print(f"❌ 对话测试失败: {str(e)}")
        return False

def run_all_tests():
    """运行所有测试"""
    print("🚀 开始运行DeepSeek测试...")
    print("=" * 50)
    
    # 测试API key
    if not test_api_key():
        return
    
    # 测试模型连接
    if not test_model_connection():
        return
    
    # 测试对话功能
    if not test_simple_conversation():
        return
    
    print("=" * 50)
    print("🎉 所有测试通过！DeepSeek集成正常工作。")

if __name__ == "__main__":
    run_all_tests()

