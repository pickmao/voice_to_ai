# DeepSeek 集成测试项目

这个项目演示了如何使用 LangChain 集成 DeepSeek 模型，并包含了完整的测试功能和MCP客户端。

## 文件结构

- `deepseek_integration.py` - 主要的 DeepSeek 集成代码，包含测试功能
- `test_deepseek.py` - 独立的测试脚本
- `deepseek_mcp_client.py` - 自动测试的MCP客户端
- `interactive_mcp_client.py` - 交互式MCP客户端
- `requirements.txt` - 项目依赖
- `my_server.py` - FastMCP 服务器示例
- `my_client.py` - 基础FastMCP 客户端示例

## 安装步骤

1. **安装依赖包**：
   ```bash
   pip install -r requirements.txt
   ```

2. **设置环境变量**：
   在项目根目录创建 `.env` 文件：
   ```
   deepseekkey=你的实际DeepSeek_API_key
   ```

## 运行测试

### 方法1：运行主文件测试
```bash
python deepseek_integration.py
```

### 方法2：运行独立测试脚本
```bash
python test_deepseek.py
```

## MCP客户端测试

### 自动测试客户端
```bash
python deepseek_mcp_client.py
```
这个客户端会自动运行一系列测试用例，展示LLM和MCP工具的结合使用。

### 交互式客户端
```bash
python interactive_mcp_client.py
```
这个客户端允许你手动输入问题，体验LLM和MCP工具的交互。

**交互式客户端功能**：
- 输入问候语（如："你好，我叫张三"）会调用MCP工具
- 输入其他内容会直接与DeepSeek LLM对话
- 输入 'quit' 或 'exit' 退出程序

## 测试内容

测试包括以下功能：

1. **API Key 验证** - 检查环境变量是否正确设置
2. **依赖包检查** - 验证必要的包是否可以正常导入
3. **模型连接测试** - 测试与 DeepSeek 模型的连接
4. **对话功能测试** - 测试基本的对话功能
5. **MCP工具集成** - 测试LLM与MCP工具的结合使用

## 预期输出

### 基础测试输出
```
🚀 开始运行DeepSeek测试...
==================================================
✅ API key已正确设置
✅ 模型连接测试成功
模型回复: 连接成功
✅ 对话测试成功
用户: 1+1等于几？
AI: 1+1等于2
==================================================
🎉 所有测试通过！DeepSeek集成正常工作。
```

### MCP客户端输出示例
```
🤖 DeepSeek MCP 交互式客户端
==================================================
💡 使用说明:
  - 输入问候语（如：你好，我叫张三）会调用MCP工具
  - 输入其他内容会直接与DeepSeek LLM对话
  - 输入 'quit' 或 'exit' 退出程序
==================================================

💭 请输入您的问题: 你好，我叫张三

🔍 分析用户输入: 你好，我叫张三
🤖 LLM分析结果: GREET
📞 检测到问候意图，调用MCP工具...
👤 提取的名字: 张三
🔧 MCP工具结果: Hello, 张三!
✅ 回复: 你好张三！很高兴认识你！
```

## 故障排除

### 常见问题

1. **API Key 错误**：
   - 确保在 `.env` 文件中设置了正确的 `deepseekkey`
   - 确保 API key 是有效的

2. **导入错误**：
   - 运行 `pip install -r requirements.txt` 安装所有依赖

3. **连接超时**：
   - 检查网络连接
   - 确认 API key 有足够的配额

4. **MCP服务器错误**：
   - 确保 `my_server.py` 正在运行
   - 检查服务器路径是否正确

## 注意事项

- 请确保 `.env` 文件不要提交到版本控制系统
- 定期检查 API key 的有效性和配额
- 在生产环境中使用更安全的密钥管理方式
- MCP客户端需要先启动MCP服务器才能正常工作 