"""
Rich Chinese Demo Knowledge Graph Generator for Semantica Explorer
Generates a comprehensive demonstration graph covering:
- AI & Tech Companies, Founders, LLM Models & Algorithms
- Financial Risk & Credit Decisions with full Causal Chains
- Compliance Policies & Research Papers
- Full 2D layout coordinates & temporal ranges for interactive exploration
"""

import json
import math
import os
import random
import sys
import time
from datetime import datetime

if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

def generate_rich_demo_graph(output_path="demo_graph_export.json"):
    nodes = []
    edges = []

    # 1. Organizations & Companies (企业/机构)
    companies = [
        {"id": "org_deepseek", "label": "DeepSeek (深度求索)", "type": "Company", "properties": {"founded": 2023, "city": "杭州", "sector": "人工智能/通用大模型", "valuation": "100亿+ RMB", "x": -250, "y": -120}},
        {"id": "org_highflyer", "label": "幻方量化 (High-Flyer)", "type": "Company", "properties": {"founded": 2015, "city": "杭州", "sector": "量化对冲基金/AI超算", "aum": "600亿 RMB", "x": -380, "y": -180}},
        {"id": "org_alibaba", "label": "阿里巴巴集团", "type": "Company", "properties": {"founded": 1999, "city": "杭州", "sector": "云计算/电子商务", "market_cap": "2000亿美元", "x": 120, "y": -180}},
        {"id": "org_aliyun", "label": "阿里云计算 (Aliyun)", "type": "Company", "properties": {"founded": 2009, "city": "杭州", "sector": "云计算/大模型算力基础设施", "x": 260, "y": -130}},
        {"id": "org_zhipu", "label": "智谱AI (Zhipu.AI)", "type": "Company", "properties": {"founded": 2019, "city": "北京", "sector": "认知大模型/基座算法", "origin": "清华大学KEG实验室", "x": 20, "y": -280}},
        {"id": "org_antgroup", "label": "蚂蚁科技集团", "type": "Company", "properties": {"founded": 2014, "city": "杭州", "sector": "金融科技/图数据库/智能风控", "x": 150, "y": 60}},
        {"id": "org_baai", "label": "智源研究院 (BAAI)", "type": "ResearchOrg", "properties": {"founded": 2018, "city": "北京", "sector": "非营利AI科研机构", "x": -80, "y": -280}},
        {"id": "org_tsinghua", "label": "清华大学计算机系", "type": "University", "properties": {"city": "北京", "academic_tier": "985/双一流", "x": -10, "y": -400}},
    ]

    # 2. Persons / Key Researchers (人物与专家)
    people = [
        {"id": "person_liang", "label": "梁文锋", "type": "Person", "properties": {"role": "创始人 & CEO", "org": "深度求索 / 幻方量化", "title": "量化科学家 / 大模型架构师", "x": -340, "y": -40}},
        {"id": "person_tang", "label": "唐杰教授", "type": "Person", "properties": {"role": "首席科学家 / 教授", "org": "清华大学 / 智谱AI", "title": "IEEE Fellow / 知识图谱专家", "x": 50, "y": -350}},
        {"id": "person_zhang_san", "label": "张三 (资深算法架构师)", "type": "Person", "properties": {"role": "知识图谱与Agent架构负责人", "credit_score": 750, "dept": "认知智能实验室", "x": -50, "y": 140}},
        {"id": "person_li_si", "label": "李四 (首席风控合规官)", "type": "Person", "properties": {"role": "风险审核委员会主席", "title": "注册金融分析师 CFA", "x": 60, "y": 260}},
    ]

    # 3. AI Models & Algorithms (大模型与核心算法)
    models = [
        {"id": "model_deepseek_v3", "label": "DeepSeek-V3 (MoE基座模型)", "type": "AIModel", "properties": {"param_count": "671B", "active_params": "37B", "context_window": "128K", "release_date": "2024-12", "x": -220, "y": 80}},
        {"id": "model_deepseek_r1", "label": "DeepSeek-R1 (强化学习推理模型)", "type": "AIModel", "properties": {"param_count": "671B", "features": "自驱长思考链 / 逻辑演推 / 数学竞赛能力", "release_date": "2025-01", "x": -270, "y": 200}},
        {"id": "model_qwen_2_5", "label": "Qwen2.5-72B (通义千问大模型)", "type": "AIModel", "properties": {"param_count": "72B", "context_window": "128K", "license": "Apache 2.0 开源", "x": 300, "y": -30}},
        {"id": "model_glm_4_plus", "label": "GLM-4-Plus (智谱超拟人大模型)", "type": "AIModel", "properties": {"context_window": "128K", "specialty": "中文复杂长文本 / 工具调用", "x": 120, "y": -30}},
        {"id": "model_bge_m3", "label": "BGE-M3 (多语言混合向量模型)", "type": "EmbeddingModel", "properties": {"dim": 1024, "context": 8192, "provider": "智源研究院", "features": "密集+稀疏+多向量三合一", "x": -100, "y": -160}},
        {"id": "tech_mla", "label": "MLA 多头潜在注意力机制", "type": "Algorithm", "properties": {"field": "Transformer推理加速", "advantage": "KV Cache 压缩至 1/8", "x": -370, "y": 140}},
        {"id": "tech_dsa_rete", "label": "Semantica 确定性前向链推理引擎", "type": "Algorithm", "properties": {"algorithm": "Rete Algorithm / Datalog", "latency": "< 2ms", "x": -80, "y": 240}},
    ]

    # 4. Applications & Business Entities (业务场景与资产)
    business = [
        {"id": "app_loan_001", "label": "信贷授信申请 #LN-20260819", "type": "LoanApplication", "properties": {"applicant": "张三", "amount": 500000, "term": "36期", "purpose": "智能科技初创资金", "status": "approved", "x": -10, "y": 30}},
        {"id": "policy_credit_v2", "label": "个人零售信贷风控规程 V2.5", "type": "Policy", "properties": {"max_dti": 0.50, "min_credit_score": 650, "issuer": "金融风险委员会", "x": 200, "y": 160}},
        {"id": "policy_data_security", "label": "AI系统安全与合规治理准则", "type": "Policy", "properties": {"standard": "可解释、可追溯、因果留痕要求", "scope": "高风险智能决策", "x": 100, "y": 360}},
    ]

    # 5. Decisions & Causal Chains (决策与因果记录)
    decisions = [
        {
            "id": "dec_eval_01",
            "label": "决策 #1: 申请人信用资质合规性初审",
            "type": "Decision",
            "properties": {
                "category": "qualification_check",
                "outcome": "passed",
                "confidence": 0.98,
                "reasoning": "申请人征信评分 750 (远超 650 分准入门槛)，无任何失信或逾期不良记录。",
                "timestamp": "2026-08-19T08:30:00",
                "x": -140,
                "y": 340
            }
        },
        {
            "id": "dec_risk_02",
            "label": "决策 #2: 大模型赋能风控模型交叉核验",
            "type": "Decision",
            "properties": {
                "category": "cross_validation",
                "outcome": "verified",
                "confidence": 0.95,
                "reasoning": "通过 DeepSeek-R1 强化推理分析资产负债比 (DTI 26% < 50%)，测算违约概率 < 0.08%。",
                "timestamp": "2026-08-19T08:35:00",
                "x": -260,
                "y": 360
            }
        },
        {
            "id": "dec_final_03",
            "label": "决策 #3: 50万信贷额度终审准入并核准利率 4.2%",
            "type": "Decision",
            "properties": {
                "category": "final_approval",
                "outcome": "approved_rate_4.2pct",
                "confidence": 0.97,
                "reasoning": "资质初审与大模型交叉核验全部通过，前置因果链完整，决策符合 AI 治理安全准则，批准授信。",
                "timestamp": "2026-08-19T08:40:00",
                "x": -60,
                "y": 450
            }
        }
    ]

    all_nodes = companies + people + models + business + decisions
    for item in all_nodes:
        nodes.append({
            "id": item["id"],
            "content": item["label"],
            "label": item["label"],
            "type": item["type"],
            "properties": item["properties"],
            "metadata": item["properties"]
        })

    # 6. Semantically Rich Relationships (关联边)
    relationship_list = [
        # 人物与企业
        ("person_liang", "org_highflyer", "FOUNDED", {"role": "创始人/控股股东"}),
        ("person_liang", "org_deepseek", "FOUNDED", {"role": "CEO/技术带头人"}),
        ("org_highflyer", "org_deepseek", "INCUBATED", {"compute": "万卡超算集群支持"}),
        ("person_tang", "org_tsinghua", "PROFESSOR_AT", {"dept": "知识工程实验室 KEG"}),
        ("person_tang", "org_zhipu", "CO_FOUNDED", {"role": "首席科学家"}),
        ("org_tsinghua", "org_zhipu", "TECH_TRANSFER", {"origin": "清华科技成果转化"}),
        ("person_zhang_san", "org_antgroup", "COLLABORATES_WITH", {"field": "图智能推理"}),
        ("person_li_si", "org_antgroup", "WORKS_AT", {"dept": "风险管理部"}),

        # 企业与模型研发
        ("org_deepseek", "model_deepseek_v3", "DEVELOPED", {"year": 2024}),
        ("org_deepseek", "model_deepseek_r1", "DEVELOPED", {"year": 2025}),
        ("org_deepseek", "tech_mla", "INVENTED", {"patent": "多头潜在注意力压缩"}),
        ("model_deepseek_v3", "tech_mla", "IMPLEMENTS", {"compression_ratio": "8x"}),
        ("model_deepseek_r1", "model_deepseek_v3", "BASED_ON", {"method": "冷启动与强化学习"}),

        ("org_aliyun", "org_alibaba", "SUBSIDIARY_OF", {}),
        ("org_aliyun", "model_qwen_2_5", "DEVELOPED", {"series": "Qwen 2.5"}),
        ("org_zhipu", "model_glm_4_plus", "DEVELOPED", {"series": "GLM-4"}),
        ("org_baai", "model_bge_m3", "DEVELOPED", {"open_source": True}),

        # 算法与语义基础设施
        ("tech_dsa_rete", "model_deepseek_r1", "HYBRID_REASONING", {"feature": "逻辑规则+神经推理"}),
        ("model_bge_m3", "tech_dsa_rete", "SEMANTIC_INDEX", {"dim": 1024}),

        # 业务信贷场景
        ("person_zhang_san", "app_loan_001", "SUBMITTED", {"apply_time": "2026-08-19"}),
        ("app_loan_001", "policy_credit_v2", "EVALUATED_AGAINST", {}),
        ("person_li_si", "policy_credit_v2", "FORMULATED", {}),
        ("policy_credit_v2", "policy_data_security", "GOVERNED_BY", {}),

        # 决策因果证据推导链
        ("app_loan_001", "dec_eval_01", "TRIGGERS", {}),
        ("dec_eval_01", "dec_risk_02", "CAUSED", {"weight": 1.0, "type": "前置条件满足"}),
        ("model_deepseek_r1", "dec_risk_02", "SUPPORTED", {"method": "反欺诈强化推理"}),
        ("dec_risk_02", "dec_final_03", "CAUSED", {"weight": 1.0, "type": "核验合规推导终审"}),
        ("dec_final_03", "policy_data_security", "COMPLIES_WITH", {"audit_status": "audited"}),
        ("dec_final_03", "app_loan_001", "APPLIES_TO", {"result": "approved"})
    ]

    for idx, (src, tgt, rel_type, meta) in enumerate(relationship_list):
        edges.append({
            "id": f"edge_{idx+1}_{src}_{tgt}",
            "familyId": f"edge_{idx+1}_{src}_{tgt}",
            "source_id": src,
            "target_id": tgt,
            "type": rel_type,
            "weight": 1.0,
            "properties": meta,
            "metadata": meta
        })

    graph_dict = {
        "graph_id": "semantica_chinese_enterprise_demo",
        "nodes": nodes,
        "edges": edges,
        "statistics": {
            "node_count": len(nodes),
            "edge_count": len(edges)
        }
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(graph_dict, f, ensure_ascii=False, indent=2)

    print(f"🎉 成功生成包含 {len(nodes)} 个节点、{len(edges)} 条语义关联的高拟真中文演示知识图谱！")
    print(f"📁 导出路径: {output_path}")

if __name__ == "__main__":
    generate_rich_demo_graph()
