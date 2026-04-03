import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import time
from rag.rag_service import RagSummarizeService

test_cases = [
    {"question": "首次使用扫地机器人需要做什么？", "keywords": ["拆除", "包装", "充电", "建图"]},
    {"question": "开机后机器人不移动怎么办？", "keywords": ["防撞条", "电源线", "万向轮", "重启"]},
    {"question": "机器人找不到充电座怎么处理？", "keywords": ["充电座", "障碍物", "回充"]},
    {"question": "APP无法连接机器人怎么办？", "keywords": ["WiFi", "2.4G", "重启"]},
    {"question": "主刷需要多久更换一次？", "keywords": ["更换", "月"]},
]

print("=" * 60)
print("RAG 检索测试")
print("=" * 60)

rag = RagSummarizeService()

total_matched = 0
total_keywords = 0

for i, case in enumerate(test_cases, 1):
    print(f"\n[{i}/{len(test_cases)}] {case['question']}")
    
    try:
        start = time.time()
        result = rag.rag_summarize_with_stats(case['question'])
        elapsed = time.time() - start
        
        answer = result['answer']
        matched = sum(1 for kw in case['keywords'] if kw in answer)
        total_matched += matched
        total_keywords += len(case['keywords'])
        score = matched / len(case['keywords']) * 100
        
        status = "PASS" if score >= 50 else "FAIL"
        print(f"  [{status}] 关键词: {matched}/{len(case['keywords'])} ({score:.0f}%)")
        print(f"  耗时: {elapsed:.2f}s")
        print(f"  回答: {answer[:80]}..." if len(answer) > 80 else f"  回答: {answer}")
        
        # 打印命中统计信息
        print(f"  命中文档数: {result['hit_count']}")
        print(f"  总文档数: {result['total_docs']}")
        
    except Exception as e:
        print(f"  ERROR: {e}")

print("\n" + "=" * 60)
overall = total_matched / total_keywords * 100 if total_keywords > 0 else 0
print(f"总匹配: {total_matched}/{total_keywords}")
print(f"正确率: {overall:.1f}%")
print("=" * 60)
