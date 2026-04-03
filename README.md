# 智扫通机器人智能客服系统

## 项目概述

智扫通是一个基于大语言模型（LLM）和检索增强生成（RAG）技术的智能客服系统，专门为扫地机器人产品提供智能问答服务。该系统采用 LangChain Agent 架构，支持流式输出，能够根据用户问题智能检索知识库并生成准确的回答。

## 技术架构

### 核心技术栈

- **大语言模型**: 支持多种模型工厂配置
- **LangChain**: Agent 框架和工具调用
- **Chroma**: 向量数据库，用于存储和检索文档嵌入
- **Streamlit**: Web 用户界面
- **Python**: 主要开发语言

### 架构设计模式

- **ReAct Agent**: 结合推理和行动的智能代理
- **中间件模式**: 支持动态提示词切换和日志监控
- **RAG 检索增强**: 从知识库中检索相关文档辅助生成回答

## 项目结构

```
AI大模型RAG与智能体开发_Agent项目(1)/
├── agent/                     # Agent 智能体模块
│   ├── tools/                 # Agent 工具集
│   │   ├── agent_tools.py    # 核心工具定义
│   │   └── middleware.py     # 中间件（监控、日志、提示词切换）
│   ├── chroma_db/             # Agent 使用的向量数据库
│   └── react_agent.py        # ReAct Agent 主类
├── rag/                       # RAG 服务模块
│   ├── rag_service.py        # RAG 总结服务
│   ├── vector_store.py        # 向量存储服务
│   └── chroma_db/             # RAG 使用的向量数据库
├── model/                     # 模型工厂模块
│   └── factory.py            # LLM 和 Embedding 模型配置
├── config/                    # 配置文件目录
│   ├── agent.yml             # Agent 配置
│   ├── chroma.yml            # Chroma 向量库配置
│   ├── prompts.yml           # 提示词配置
│   └── rag.yml               # RAG 配置
├── prompts/                   # 提示词模板目录
│   ├── main_prompt.txt       # 主提示词（客服场景）
│   ├── rag_summarize.txt     # RAG 总结提示词
│   └── report_prompt.txt     # 报告生成提示词
├── utils/                     # 工具类模块
│   ├── config_handler.py     # 配置加载器
│   ├── file_handler.py       # 文件处理工具
│   ├── logger_handler.py     # 日志处理器
│   ├── path_tool.py          # 路径工具
│   └── prompt_loader.py      # 提示词加载器
├── data/                      # 数据目录
│   ├── external/             # 外部数据
│   │   └── records.csv       # 用户使用记录
│   ├── 扫地机器人100问.pdf   # 产品知识文档
│   ├── 扫地机器人100问2.txt
│   ├── 扫拖一体机器人100问.txt
│   ├── 故障排除.txt
│   ├── 维护保养.txt
│   └── 选购指南.txt
├── logs/                      # 日志目录
├── app.py                     # Streamlit Web 应用入口
└── md5.text                   # 文档 MD5 记录（去重用）
```

## 核心模块说明

### 1. Agent 模块 (agent/)

#### react_agent.py - ReAct Agent 主类

负责初始化和管理 LangChain Agent，支持流式输出执行。

**主要功能**:
- 初始化 Agent 实例
- 执行流式查询
- 管理对话上下文

#### tools/agent_tools.py - Agent 工具集

定义 Agent 可调用的各种工具函数：

| 工具名称 | 功能描述 |
|---------|---------|
| `rag_summarize` | 从向量存储中检索参考资料并总结 |
| `get_weather` | 获取指定城市天气信息 |
| `get_user_location` | 获取用户所在城市 |
| `get_user_id` | 获取用户 ID |
| `get_current_month` | 获取当前月份 |
| `fetch_external_data` | 从外部系统获取用户使用记录 |
| `fill_context_for_report` | 为报告生成场景填充上下文 |

#### tools/middleware.py - 中间件

实现中间件钩子函数：

| 中间件名称 | 功能描述 |
|-----------|---------|
| `monitor_tool` | 监控工具调用，记录执行日志 |
| `log_before_model` | 模型执行前日志记录 |
| `report_prompt_switch` | 动态切换提示词（客服/报告） |

### 2. RAG 模块 (rag/)

#### vector_store.py - 向量存储服务

负责文档加载、分片和向量化存储：

- 从 data/ 目录加载 txt 和 pdf 文档
- 使用 MD5 去重机制避免重复加载
- 文本分片处理（可配置分片大小和重叠）
- 向量存储到 Chroma 数据库
- 支持相似度检索

#### rag_service.py - RAG 总结服务

实现检索增强生成流程：

1. 接收用户问题
2. 从向量库检索相关文档
3. 构建包含上下文的提示词
4. 调用 LLM 生成总结回答

### 3. 模型模块 (model/)

#### factory.py - 模型工厂

统一管理 LLM 和 Embedding 模型配置，支持不同模型的灵活切换。

### 4. 工具模块 (utils/)

| 文件 | 功能描述 |
|-----|---------|
| `config_handler.py` | YAML 配置文件加载和解析 |
| `file_handler.py` | 文件读写、PDF 解析、MD5 计算等 |
| `logger_handler.py` | 统一日志管理 |
| `path_tool.py` | 路径处理工具 |
| `prompt_loader.py` | 提示词模板加载 |

### 5. 应用入口 (app.py)

Streamlit Web 应用，提供友好的交互界面：

- 聊天消息展示
- 流式响应输出
- 会话状态管理

## 配置说明

### Chroma 配置 (config/chroma.yml)

```yaml
collection_name: agent
persist_directory: chroma_db
k: 3                          # 检索返回的文档数量
data_path: data               # 知识文档目录
md5_hex_store: md5.text       # MD5 去重记录文件
allow_knowledge_file_type: ["txt", "pdf"]
chunk_size: 200               # 文本分片大小
chunk_overlap: 20             # 分片重叠大小
separators: ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]
```

### Agent 配置 (config/agent.yml)

```yaml
external_data_path: data/external/records.csv   # 外部用户数据路径
```

### RAG 配置 (config/rag.yml)

```yaml
chat_model_name: qwen3-max           # 阿里云通义千问大模型
embedding_model_name: text-embedding-v4   # 阿里云文本嵌入模型
```

### 模型工厂 (model/factory.py)

项目使用阿里云通义千问系列模型：
- **LLM**: `ChatTongyi` (qwen3-max)
- **Embedding**: `DashScopeEmbeddings` (text-embedding-v4)

需要配置环境变量 `DASHSCOPE_API_KEY` 以使用阿里云模型服务。

## 提示词设计

### 提示词配置 (config/prompts.yml)

```yaml
main_prompt_path: prompts/main_prompt.txt
rag_summarize_prompt_path: prompts/rag_summarize.txt
report_prompt_path: prompts/report_prompt.txt
```

### 主提示词 (prompts/main_prompt.txt)

用于常规客服场景的提示词，定义 Agent 的角色定位和回答规范。核心特点：
- 定义 ReAct 思考流程：「思考→行动→观察→再思考」
- 详细说明 7 个工具的使用场景和调用规则
- 设置报告生成的强约束流程
- 规范输出格式和思考过程展示

### RAG 提示词 (prompts/rag_summarize.txt)

用于 RAG 检索后的总结生成，指导模型如何结合参考资料回答问题：
- 严格基于参考资料回答，不编造内容
- 聚焦用户原始提问，不扩充问题范围
- 输出纯文本格式，不封装为结构化数据

### 报告提示词 (prompts/report_prompt.txt)

用于生成个性化使用报告的提示词：
- 定义报告生成所需的工具调用流程
- 输出 Markdown 格式报告
- 包含使用情况分析和保养建议

## 工作流程

### 常规问答流程

```
用户提问 → ReAct Agent → 工具调用
                              ↓
                        rag_summarize
                              ↓
                        向量库检索
                              ↓
                        LLM 总结生成
                              ↓
                        流式输出回答
```

### 报告生成流程

```
用户请求报告 → fill_context_for_report
                        ↓
                  中间件检测到标记
                        ↓
                  切换 report_prompt
                        ↓
                  调用多个工具获取数据
                        ↓
                  生成个性化报告
```

## 依赖环境

- Python 3.10+
- langchain
- langchain-chroma
- langchain-community
- streamlit
- PyPDF2 (PDF 处理)
- PyYAML
- chromadb

## 运行方式

### 启动 Web 应用

```bash
streamlit run app.py
```

### 初始化知识库（如需要加载新文档）

```bash
cd rag
python -c "from vector_store import VectorStoreService; vs = VectorStoreService(); vs.load_document()"
```

## 功能特点

1. **智能问答**: 基于产品知识库的精准回答
2. **RAG 检索**: 向量相似度匹配获取相关参考
3. **动态提示词**: 根据场景自动切换提示词模板
4. **流式输出**: 支持实时流式响应，提升用户体验
5. **中间件监控**: 完整记录工具调用和模型交互日志
6. **报告生成**: 支持个性化使用报告生成
7. **知识库管理**: 支持 txt 和 pdf 文档自动加载，支持去重

## 日志查看

运行日志存储在 `logs/` 目录下，可用于排查问题和监控 Agent 行为。
