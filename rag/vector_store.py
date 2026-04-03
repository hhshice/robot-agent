from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from utils.config_handler import chroma_conf
from model.factory import embed_model
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.path_tool import get_abs_path
from utils.file_handler import pdf_loader, txt_loader, listdir_with_allowed_type, get_file_md5_hex
from utils.logger_handler import logger
import os


class VectorStoreService:
    def __init__(self):
        self.persist_directory = chroma_conf["persist_directory"].replace("chroma_db", "faiss_index")
        self.vector_store = None
        self._load_vector_store()

        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=chroma_conf["chunk_size"],
            chunk_overlap=chroma_conf["chunk_overlap"],
            separators=chroma_conf["separators"],
            length_function=len,
        )

    def _load_vector_store(self):
        if os.path.exists(self.persist_directory) and os.path.exists(os.path.join(self.persist_directory, "index.faiss")):
            try:
                self.vector_store = FAISS.load_local(
                    self.persist_directory,
                    embed_model,
                    allow_dangerous_deserialization=True
                )
                logger.info(f"[向量库]加载已有向量库: {self.persist_directory}")
            except Exception as e:
                logger.warning(f"[向量库]加载失败，将创建新向量库: {e}")
                self.vector_store = None
        else:
            self.vector_store = None

    def get_retriever(self):
        if self.vector_store is None:
            raise ValueError("向量库未初始化，请先调用 load_document() 加载文档")
        return self.vector_store.as_retriever(search_kwargs={"k": chroma_conf["k"]})

    def load_document(self):
        def check_md5_hex(md5_for_check: str):
            if not os.path.exists(get_abs_path(chroma_conf["md5_hex_store"])):
                open(get_abs_path(chroma_conf["md5_hex_store"]), "w", encoding="utf-8").close()
                return False
            with open(get_abs_path(chroma_conf["md5_hex_store"]), "r", encoding="utf-8") as f:
                for line in f.readlines():
                    line = line.strip()
                    if line == md5_for_check:
                        return True
                return False

        def save_md5_hex(md5_for_check: str):
            with open(get_abs_path(chroma_conf["md5_hex_store"]), "a", encoding="utf-8") as f:
                f.write(md5_for_check + "\n")

        def get_file_documents(read_path: str):
            if read_path.endswith("txt"):
                return txt_loader(read_path)
            if read_path.endswith("pdf"):
                return pdf_loader(read_path)
            return []

        allowed_files_path: list[str] = listdir_with_allowed_type(
            get_abs_path(chroma_conf["data_path"]),
            tuple(chroma_conf["allow_knowledge_file_type"]),
        )

        all_new_documents = []

        for path in allowed_files_path:
            md5_hex = get_file_md5_hex(path)

            if check_md5_hex(md5_hex):
                logger.info(f"[加载知识库]{path}内容已经存在知识库内，跳过")
                continue

            try:
                documents: list[Document] = get_file_documents(path)

                if not documents:
                    logger.warning(f"[加载知识库]{path}内没有有效文本内容，跳过")
                    continue

                split_document: list[Document] = self.spliter.split_documents(documents)

                if not split_document:
                    logger.warning(f"[加载知识库]{path}分片后没有有效文本内容，跳过")
                    continue

                all_new_documents.extend(split_document)
                save_md5_hex(md5_hex)
                logger.info(f"[加载知识库]{path} 内容解析成功，{len(split_document)} 个分片")

            except Exception as e:
                logger.error(f"[加载知识库]{path}加载失败：{str(e)}", exc_info=True)
                continue

        if all_new_documents:
            batch_size = 10
            for i in range(0, len(all_new_documents), batch_size):
                batch = all_new_documents[i:i + batch_size]
                if self.vector_store is None:
                    self.vector_store = FAISS.from_documents(batch, embed_model)
                    logger.info(f"[向量库]创建向量库，批次 {i//batch_size + 1}/{(len(all_new_documents)-1)//batch_size + 1}")
                else:
                    self.vector_store.add_documents(batch)
                    logger.info(f"[向量库]添加文档，批次 {i//batch_size + 1}/{(len(all_new_documents)-1)//batch_size + 1}")

            os.makedirs(self.persist_directory, exist_ok=True)
            self.vector_store.save_local(self.persist_directory)
            logger.info(f"[向量库]保存完成，共 {len(all_new_documents)} 个文档 -> {self.persist_directory}")


if __name__ == '__main__':
    vs = VectorStoreService()
    vs.load_document()

    retriever = vs.get_retriever()
    res = retriever.invoke("首次使用")
    for r in res:
        print(r.page_content)
        print("-" * 20)
