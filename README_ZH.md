# Semantica — 面向上下文与可审计 AI 系统的图原生基础设施

<div align="center">

<img src="Semantica Logo.png" alt="Semantica" width="420"/>

### 为 AI 智能体打造的图原生基础设施 · 开源可自托管的 AI 决策与认知中枢

> 摄取企业多源异构数据，抽取关键知识，构建**上下文图谱 (Context Graph)** 与**知识图谱 (Knowledge Graph)**，并在其上执行图分析与因果演绎推理，全流程内置可解释、可追溯的决策证据链。

**决策智能 (Decision Intelligence) &nbsp;·&nbsp; 上下文管理 (Context Management) &nbsp;·&nbsp; 确定性推理 (Deterministic Reasoning)**

**本体模式工程 (Ontology Engineering) &nbsp;·&nbsp; 全链路数据血缘 (PROV-O Traceability) &nbsp;·&nbsp; 零厂商锁定 (Zero Lock-In)**

[English Document](README.md) &nbsp;·&nbsp; [前端探索工作台文档](explorer/README_ZH.md) &nbsp;·&nbsp; [系统架构白皮书](ARCHITECTURE_ZH.md)

</div>

---

## 📖 为什么选择 Semantica？

大多数 AI Agent（智能体）的行动往往缺乏留痕和依据。它们通常只存储高维向量嵌入（Embeddings）而非真正的语义，导致上下文无法解释、决策过程无法追溯与审计。

在金融授信、医疗诊断、法律合规与工业制造等高风险场景中，这种黑盒是合规的致命缺陷。**Semantica 作为确定性的基础设施层，位于 LLM、向量数据库与 Agent 框架之下** —— 知识图谱的构建、逻辑推理与证据溯源过程完全无需依赖黑盒大模型，具备 100% 的确定性。

| 维度对比 | 传统向量数据库 (RAG) | 简单 LLM 记忆上下文 | **Semantica 认知图谱平台** |
| :--- | :--- | :--- | :--- |
| **知识召回机制** | 向量相似度检索 (Top-K) | 有限 Token 上下文窗口 | **图拓扑遍历 + 语义混合关联检索** |
| **决策历史沉淀** | 不持久化 / 孤立存储 | 对话结束后即丢失 | **一等公民对象，支持因果先例审计与追溯** |
| **数据溯源依据** | 无溯源依据 | 无溯源依据 | **遵循 W3C PROV-O 标准，全源头关联链** |
| **逻辑推理模式** | 概率生成（偶发幻觉） | 概率生成（难以复核） | **确定性前向链 / Rete 网络 / Datalog 逻辑** |
| **本体约束与治理** | 无 Schema 约束 | 无约束 | **SHACL 语义校验、SKOS 受控词表、OWL 模式** |
| **实体歧义与冲突** | 相互覆盖 / 产生噪声 | 无法判断冲突 | **多源冲突告警、属性比对与实体消歧融合** |

---

## 🛠️ 核心功能矩阵

- 🕸️ **上下文图谱 (Context Graphs)**：为 Agent 打造结构化、可随时关联检索的动态知识图谱。
- ⚖️ **决策智能体系 (Decision Intelligence)**：决策作为一等公民对象存储，支持因果链回溯、先例检索与影响域分析。
- 🛡️ **AI 治理与本体工程 (Ontology & Governance)**：内置 SHACL 约束校验、多源事实冲突检测、OWL 模式生成与 SKOS 受控词表可视化管理。
- 🔍 **W3C PROV-O 全程审计血缘**：每个抽取的事实与推理结论均自动记录实体、活动与代理人血缘关系，支持导出为 JSON、CSV 或 RDF。
- 🧠 **确定性演绎推理引擎**：内置前向链（Forward Chaining）、Rete 规则网络、Datalog 与 SPARQL 1.1 查询引擎。
- 🌐 **知识提取流水线**：涵盖多源数据摄入、实体感知智能分块、NER/关系/事件抽取、跨源实体对齐消歧（Entity Resolution）与属性融合。
- 📊 **交互式图谱探索工作台 (Knowledge Explorer)**：基于 React 19 + Sigma.js 的高性能可视化仪表盘，提供全中文专业操作界面。
- 💾 **多模态图存储支持**：原生兼容 RDF 图库（Oxigraph、Apache Jena、Blazegraph）与属性图 LPG（Neo4j、FalkorDB、Apache AGE、Amazon Neptune）。

---

## 🏗️ 架构全景

```mermaid
flowchart TD
    %% ── 数据源层 ──
    subgraph SRC["🗂️ 多源数据输入 (semantica.ingest)"]
        direction LR
        F["📄 文档文件\nPDF · DOCX · TXT · CSV · JSON"]
        DB["🗃️ 数据库\nPostgreSQL · MySQL · SQLite · DuckDB"]
        CL["☁️ 数据仓库\nSnowflake · Databricks Unity"]
    end

    %% ── 抽取与融合流水线 ──
    F & DB & CL --> PRS["🔍 结构解析 (semantica.parse)"]
    PRS --> NRM["🧹 格式规范化 (semantica.normalize)"]
    NRM --> SPL["✂️ 实体感知分块 (semantica.split)"]
    SPL --> EXT["🔬 语义三元组与实体抽取 (semantica.semantic_extract)"]
    EXT --> CFT["⚠️ 事实冲突探测 (semantica.conflicts)"]
    CFT --> DDP["🔁 实体对齐与消歧融合 (semantica.deduplication)"]
    DDP --> KGB["🕸️ 知识图谱构建 (semantica.kg)"]

    %% ── 知识增强与推理层 ──
    KGB --> ONT["本体模式工程 (OWL / SHACL / SKOS)"]
    KGB --> RSN["确定性推理引擎 (Rete / Datalog / SPARQL)"]
    KGB --> PRV["W3C PROV-O 数据血缘 (Provenance)"]
    KGB --> CTX["决策因果证据链 (Decision Intelligence)"]

    %% ── 上层服务与应用 ──
    ONT & RSN & PRV & CTX --> EXP["📦 知识导出 (RDF / JSON-LD / Cypher / CSV)"]
    ONT & RSN & PRV & CTX --> EXP2["🖥️ 知识图谱探索工作台 (Explorer Web UI)"]
```

---

## ⚡ 快速上手

### 1. 安装

```bash
# 基础安装
pip install semantica

# 包含全功能 Web 探索工作台的完整安装
pip install "semantica[explorer]"
```

### 2. Python 代码示例：构建图谱并执行因果决策审计

```python
from semantica.context import ContextGraph

# 1. 初始化上下文知识图谱
kg = ContextGraph(namespace="urn:company:kg")

# 2. 插入实体与关系
kg.add_node("cust_101", type="Customer", properties={"name": "张三", "risk_score": 0.15})
kg.add_node("loan_app_99", type="LoanApplication", properties={"amount": 500000, "status": "pending"})
kg.add_edge("cust_101", "SUBMITTED", "loan_app_99")

# 3. 记录一项具备因果追溯链的业务决策
decision_id = kg.record_decision(
    category="信贷审批",
    scenario="个人经营性贷款额度初审",
    reasoning="申请人风险评分 0.15 低于阈值 0.30，授信额度合规",
    outcome="approved",
    confidence=0.98,
    entities=["cust_101", "loan_app_99"]
)

# 4. 追溯因果证据链
chain = kg.trace_decision_chain(decision_id)
print("因果推导步骤:", chain)
```

---

## 🖥️ 运行知识图谱探索工作台 (Knowledge Explorer)

平台内置开箱即用的 Web 可视化看板，支持以拓扑画布漫游图谱、编写执行 SPARQL 1.1 查询、审计因果链、排查重复实体并定义本体模型：

```bash
# 启动探索服务（自动加载图谱并打开浏览器）
semantica-explorer --graph my_graph.json --port 8000
```

或者通过 Python 模块直接启动：
```bash
python -m semantica.explorer --graph my_graph.json --port 8000
```

服务启动后，在浏览器访问 **`http://localhost:8000/`** 即可进入专业中文控制台。

---

## 🗺️ 模块导航与参考

- **[semantica.ingest](semantica/ingest)**：支持 PDF、Word、数据库、数据仓库等多源异构数据摄取。
- **[semantica.semantic_extract](semantica/semantic_extract)**：中文与多语言实体识别（NER）、关系抽取与事件探测。
- **[semantica.deduplication](semantica/deduplication)**：基于语义相似度与属性距离的实体对齐与消歧融合。
- **[semantica.reasoning](semantica/reasoning)**：基于 Rete 算法的前向链演绎推理与规则执行。
- **[semantica.context](semantica/context)**：决策对象持久化、因果图分析与策略合规审计。
- **[semantica.provenance](semantica/provenance)**：W3C PROV-O 全生命周期数据血缘留痕。
- **[semantica.explorer](semantica/explorer)**：基于 Vite + React 19 的高性能全中文交互式前端。

---

## 📄 开源许可证

本项目基于 [MIT License](LICENSE) 开源。
