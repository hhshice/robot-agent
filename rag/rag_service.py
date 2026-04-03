"""
总结服务类：用户提问，搜索参考资料，将提问和参考资料提交给模型，让模型总结回复
"""
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from rag.vector_store import VectorStoreService
from utils.prompt_loader import load_rag_prompts
from langchain_core.prompts import PromptTemplate
from model.factory import chat_model


def print_prompt(prompt):
    print("="*20)
    print(prompt.to_string())
    print("="*20)
    return prompt


class RagSummarizeService(object):
    def __init__(self):
        self.vector_store = VectorStoreService()
        self.retriever = self.vector_store.get_retriever()
        self.prompt_text = load_rag_prompts()
        self.prompt_template = PromptTemplate.from_template(self.prompt_text)
        self.model = chat_model
        self.chain = self._init_chain()

    def _init_chain(self):
        chain = self.prompt_template | print_prompt | self.model | StrOutputParser()
        return chain

    def retriever_docs(self, query: str) -> list[Document]:
        return self.retriever.invoke(query)

    def rag_summarize(self, query: str) -> str:

        context_docs = self.retriever_docs(query)

        context = ""
        counter = 0
        for doc in context_docs:
            counter += 1
            context += f"【参考资料{counter}】: 参考资料：{doc.page_content} | 参考元数据：{doc.metadata}\n"

        return self.chain.invoke(
            {
                "input": query,
                "context": context,
            }
        )

    def rag_summarize_with_stats(self, query: str) -> dict:
        """
        带统计信息的 RAG 总结
        
        Args:
            query: 用户查询
            
        Returns:
            dict: 包含回答、命中文档数、命中文档详情的字典
        """
        context_docs = self.retriever_docs(query)
        
        # 统计信息
        hit_count = len(context_docs)
        hit_docs = []
        
        context = ""
        counter = 0
        for doc in context_docs:
            counter += 1
            context += f"【参考资料{counter}】: 参考资料：{doc.page_content} | 参考元数据：{doc.metadata}\n"
            
            # 记录命中文档信息
            hit_docs.append({
                "index": counter,
                "content": doc.page_content[:100] + "..." if len(doc.page_content) > 100 else doc.page_content,
                "source": doc.metadata.get("source", "unknown"),
                "score": doc.metadata.get("score", "N/A")  # 有些检索器会返回相似度分数
            })

        # 生成回答
        answer = self.chain.invoke(
            {
                "input": query,
                "context": context,
            }
        )
        
        return {
            "answer": answer,
            "hit_count": hit_count,
            "hit_docs": hit_docs,
            "total_docs": self.vector_store.vector_store.index.ntotal if hasattr(self.vector_store.vector_store, 'index') else "unknown"
        }


if __name__ == '__main__':
    rag = RagSummarizeService()
    
    # 测试带统计信息的 RAG
    result = rag.rag_summarize_with_stats("首次使用扫地机器人需要做什么")
    print("命中文档数:", result["hit_count"])
    print("总文档数:", result["total_docs"])
    print("命中文档:")
    for doc in result["hit_docs"]:
        print(f"  {doc['index']}. {doc['content']}")
        print(f"     来源: {doc['source']}")
    print("\n回答:", result["answer"])
