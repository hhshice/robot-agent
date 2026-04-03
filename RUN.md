# 项目运行指南

## 一、环境准备

### 1.1 Python 版本要求

- Python 3.10+

### 1.2 创建独立 Python 环境（必须）

为避免与系统 Python 环境冲突，**强烈建议**创建独立的虚拟环境。

#### 使用 Conda（推荐）

```bash
# 1. 创建虚拟环境
conda create -n rag_agent python=3.10

# 2. 激活虚拟环境
conda activate rag_agent

# 3. 进入项目目录
cd e:\BaiduNetdisk\download\AI大模型RAG与智能体开发_Agent项目(1)
```

#### 验证虚拟环境是否激活

激活后，命令行前面会显示虚拟环境名称：

```
(rag_agent) E:\BaiduNetdisk\download\AI大模型RAG与智能体开发_Agent项目(1)>
```

### 1.3 安装依赖

**确保已激活虚拟环境后**，安装项目依赖：

```bash
pip install -r requirements.txt
```

或手动安装：

```bash
pip install langchain langchain-core langchain-community langchain-chroma langchain-text-splitters chromadb streamlit pypdf pyyaml dashscope
```

> 国内用户可使用清华镜像加速：
> ```bash
> pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
> ```

---

## 二、API Key 配置

### 2.1 获取阿里云 DashScope API Key

1. 访问 [阿里云 DashScope 控制台](https://dashscope.console.aliyun.com/)
2. 登录/注册阿里云账号
3. 开通 DashScope 服务
4. 在「API-KEY 管理」中创建 API Key

### 2.2 配置环境变量

**Windows (PowerShell/Anaconda Prompt)** - 临时配置（当前终端有效）：

```powershell
$env:DASHSCOPE_API_KEY="你的API_KEY"
```

**Windows (CMD)** - 临时配置：

```cmd
set DASHSCOPE_API_KEY=你的API_KEY
```

**Linux/Mac** - 临时配置：

```bash
export DASHSCOPE_API_KEY="你的API_KEY"
```

**永久配置（推荐）**：

在项目根目录创建 `.env` 文件：

```
DASHSCOPE_API_KEY=你的API_KEY
```

然后安装 python-dotenv：

```bash
pip install python-dotenv
```

---

## 三、初始化知识库

### 3.1 加载文档到向量库

**确保已激活虚拟环境**，首次运行需要将 data/ 目录下的文档加载到向量数据库：

```bash
python -c "from rag.vector_store import VectorStoreService; vs = VectorStoreService(); vs.load_document()"
```

或在 Python 中执行：

```python
from rag.vector_store import VectorStoreService

vs = VectorStoreService()
vs.load_document()
```

### 3.2 验证知识库加载

```python
from rag.vector_store import VectorStoreService

vs = VectorStoreService()
retriever = vs.get_retriever()
res = retriever.invoke("扫地机器人怎么连网")
for r in res:
    print(r.page_content)
    print("-" * 20)
```

---

## 四、启动 Web 应用

### 4.1 启动 Streamlit

**确保已激活虚拟环境**：

```bash
streamlit run app.py
```

### 4.2 访问应用

浏览器自动打开 http://localhost:8501

---

## 五、运行测试

### 5.1 测试 RAG 服务

```bash
python -c "from rag.rag_service import RagSummarizeService; rag = RagSummarizeService(); print(rag.rag_summarize('小户型适合哪些扫地机器人'))"
```

### 5.2 测试 Agent

```bash
python agent/react_agent.py
```

---

## 六、常见问题

### 6.1 Conda 环境创建失败

```
CondaHTTPError: HTTP 000 CONNECTION FAILED
```

**解决方案**：更换 Conda 镜像源：

```bash
conda config --add channels https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/free/
conda config --add channels https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main/
conda config --set show_channel_urls yes
```

### 6.2 API Key 错误

```
Error: DashScope API key not found
```

**解决方案**：确保环境变量 `DASHSCOPE_API_KEY` 已正确设置。

### 6.3 向量库为空

```
检索结果为空
```

**解决方案**：先执行步骤三，初始化知识库。

### 6.4 模块导入错误

```
ModuleNotFoundError: No module named 'xxx'
```

**解决方案**：
1. 确认虚拟环境已激活：`conda activate rag_agent`
2. 重新安装依赖：`pip install -r requirements.txt`

### 6.5 Chroma 数据库锁定

```
chromadb.sqlite3: database is locked
```

**解决方案**：关闭其他使用该数据库的进程，或删除 `chroma_db/` 目录重新初始化。

### 6.6 退出虚拟环境

```bash
conda deactivate
```

### 6.7 删除虚拟环境（如需重建）

```bash
conda deactivate
conda remove -n rag_agent --all
```

---

## 七、完整运行流程（从零开始）

### 使用 Conda

```bash
# 1. 创建虚拟环境
conda create -n rag_agent python=3.10

# 2. 激活虚拟环境
conda activate rag_agent

# 3. 进入项目目录
cd e:\BaiduNetdisk\download\AI大模型RAG与智能体开发_Agent项目(1)

# 4. 安装依赖
pip install -r requirements.txt

# 5. 配置环境变量
$env:DASHSCOPE_API_KEY="你的API_KEY"

# 6. 初始化知识库
python -c "from rag.vector_store import VectorStoreService; vs = VectorStoreService(); vs.load_document()"

# 7. 启动应用
streamlit run app.py
```

---

## 八、项目文件说明

| 文件 | 用途 |
|-----|-----|
| `app.py` | Streamlit Web 应用入口 |
| `agent/react_agent.py` | ReAct Agent 主类 |
| `agent/tools/agent_tools.py` | Agent 工具函数 |
| `rag/rag_service.py` | RAG 检索服务 |
| `rag/vector_store.py` | 向量存储服务 |
| `model/factory.py` | 模型工厂 |
| `config/*.yml` | 配置文件 |
| `prompts/*.txt` | 提示词模板 |
| `data/` | 知识文档目录 |
| `requirements.txt` | 依赖清单 |

---

## 九、后续使用

每次运行项目前，只需：

```bash
# 1. 激活虚拟环境
conda activate rag_agent

# 2. 进入项目目录
cd e:\BaiduNetdisk\download\AI大模型RAG与智能体开发_Agent项目(1)

# 3. 配置环境变量（如未永久配置）
$env:DASHSCOPE_API_KEY="你的API_KEY"

# 4. 启动应用
streamlit run app.py
```
