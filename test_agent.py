from agent.react_agent import ReactAgent

print("测试 Agent 对话功能...")
print("=" * 60)

agent = ReactAgent()

print("问题: 首次使用扫地机器人需要做什么？")
print("回答:")

for chunk in agent.execute_stream("首次使用扫地机器人需要做什么？"):
    print(chunk, end="", flush=True)

print("\n" + "=" * 60)
print("测试完成!")
