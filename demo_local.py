"""
Semantica Local Demonstration Script
Demonstrating:
1. ContextGraph creation & typed nodes/edges
2. Decision Intelligence: recording AI decisions with reasoning & confidence
3. Causal linking & decision chain tracing
4. BFS neighbor traversal
5. Exporting knowledge graph to JSON
"""

import os
import sys
import json

# Ensure stdout supports UTF-8 encoding on Windows
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

from semantica.context import ContextGraph

def main():
    print("=" * 70)
    print("🚀 Semantica 本地功能演示 (Local Feature Demonstration)")
    print("=" * 70)

    # 1. 初始化上下文图谱 (Initialize Context Graph)
    print("\n[Step 1] 初始化 ContextGraph...")
    graph = ContextGraph()
    print("✅ ContextGraph 初始化完成！")

    # 2. 添加实体节点与关系 (Add Nodes & Edges)
    print("\n[Step 2] 构建业务上下文实体网络...")
    graph.add_node("user_zhang", "User", name="张三", credit_score=720, income=12000)
    graph.add_node("loan_app_001", "LoanApplication", amount=50000, term_months=24, purpose="装修")
    graph.add_node("risk_policy_v2", "Policy", name="个人零售消费信贷风控准则V2", max_dti=0.45)

    graph.add_edge("user_zhang", "loan_app_001", edge_type="applied_for", apply_date="2026-08-19")
    graph.add_edge("loan_app_001", "risk_policy_v2", edge_type="evaluated_against")
    print(f"✅ 添加实体节点完成！当前节点数: {len(graph.nodes)}, 边数: {len(graph.edges)}")

    # 3. 记录 AI 智能体决策（Decision Intelligence）
    print("\n[Step 3] 记录 AI Agent 审核决策（一等公民节点）...")
    
    # 阶段 1：资质初审决策
    d1 = graph.record_decision(
        category="qualification_check",
        scenario="申请人 [张三] 50,000 元借款资格初筛",
        reasoning="收入证明真实有效 (月薪1.2万)，征信评分 720 分，无逾期记录",
        outcome="passed_initial_screening",
        confidence=0.96,
        metadata={"applicant": "user_zhang", "application_id": "loan_app_001"}
    )
    print(f"  📌 决策 1 记录成功 [ID: {d1[:8]}...]: 初审通过 (置信度: 96%)")

    # 阶段 2：风险定价与终审决策
    d2 = graph.record_decision(
        category="risk_pricing_and_approval",
        scenario="借款方案定价与终审批准",
        reasoning="初审通过且 DTI 负债比 28% (<45% 政策上限)，评定风险等级 A2，核定年化利率 5.8%",
        outcome="approved_rate_5.8pct",
        confidence=0.93,
        metadata={"application_id": "loan_app_001", "risk_grade": "A2"}
    )
    print(f"  📌 决策 2 记录成功 [ID: {d2[:8]}...]: 审批通过并定息 5.8% (置信度: 93%)")

    # 4. 建立决策之间的因果血缘关系 (Causal Link)
    print("\n[Step 4] 建立决策因果图谱关联...")
    graph.add_causal_relationship(d1, d2, relationship_type="CAUSED")
    print("✅ 因果关系关联完成: (初审决策) ---[CAUSED]---> (终审批准决策)")

    # 5. 决策因果祖先链追溯 (Trace Causal Chain)
    print("\n[Step 5] 追溯终审决策的完整因果祖先证据链:")
    chain = graph.trace_decision_chain(d2)
    print(json.dumps(chain, indent=2, ensure_ascii=False))

    # 6. 图遍历查询 (BFS Traversal)
    print("\n[Step 6] 实体邻居跳数查询 (2-hop Neighbors of user_zhang):")
    neighbors = graph.get_neighbors("user_zhang", hops=2)
    print(f"  张三 2 跳以内的关联实体: {neighbors}")

    # 7. 导出图谱数据
    print("\n[Step 7] 导出 Context Graph 数据为字典/JSON...")
    kg_dict = graph.to_kg_dict()
    export_file = "demo_graph_export.json"
    with open(export_file, "w", encoding="utf-8") as f:
        json.dump(kg_dict, f, ensure_ascii=False, indent=2)
    print(f"✅ 图谱数据已成功导出至文件: {os.path.abspath(export_file)}")

    print("\n" + "=" * 70)
    print("🎉 本地启动与功能验证测试成功！")
    print("=" * 70)

if __name__ == "__main__":
    main()
