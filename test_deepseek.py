#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DeepSeek集成测试脚本
"""

import os
import sys
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

def test_environment():
    """测试环境设置"""
    print("🔍 检查环境设置...")
    
    # 检查API key
    api_key = os.getenv("deepseekkey")
    if not api_key:
        print("❌ 未找到DEEPSEEK_API_KEY环境变量")
        return False
    elif api_key == "your_deepseek_api_key_here":
        print("❌ 请将.env文件中的API key替换为真实的DeepSeek API key")
        return False
    else:
        print("✅ API key已正确设置")
        return True

def test_imports():
    """测试必要的包是否可以导入"""
    print("📦 检查依赖包...")
    
    try:
        from langchain_deepseek import ChatDeepSeek
        print("✅ langchain-deepseek 导入成功")
        return True
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        print("请运行: pip install -r requirements.txt")
        return False

def test_basic_functionality():
    """测试基本功能"""
    print("🧪 测试基本功能...")
    
    try:
        from langchain_deepseek import ChatDeepSeek
        
        # 创建LLM实例
        llm = ChatDeepSeek(
            model="deepseek-chat",
            temperature=0,
            api_key=os.getenv("deepseekkey")
        )
        
        # 测试简单对话
        response = llm.invoke("你好，请简单回复'测试成功'")
        print(f"✅ 基本功能测试成功")
        print(f"AI回复: {response.content}")
        return True
        
    except Exception as e:
        print(f"❌ 基本功能测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("🚀 DeepSeek集成测试开始")
    print("=" * 60)
    
    tests = [
        ("环境设置", test_environment),
        ("依赖包", test_imports),
        ("基本功能", test_basic_functionality)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 测试: {test_name}")
        if test_func():
            passed += 1
        else:
            print(f"❌ {test_name} 测试失败")
            break
    
    print("\n" + "=" * 60)
    if passed == total:
        print(f"🎉 所有测试通过! ({passed}/{total})")
        print("DeepSeek集成已准备就绪！")
    else:
        print(f"⚠️  部分测试失败 ({passed}/{total})")
        print("请检查上述错误信息并修复问题")

if __name__ == "__main__":
    main() 