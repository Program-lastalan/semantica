# Semantica — 系统架构与技术白皮书

详细说明从各类多源异构数据输入到最终知识制品输出的全生命周期数据流水线，以及决策智能生命周期。

[English Document](ARCHITECTURE.md) &nbsp;·&nbsp; [返回项目主页](README_ZH.md)

---

## 1. 全生命周期数据处理流水线

从多源数据接入、智能分块、知识抽取、冲突消歧、知识图谱构建到确定性推理与多模态存储的全景流程图：

```mermaid
flowchart TD
    %% ── 数据源层 ──────────────────────────────────────────────────────
    subgraph SRC["🗂️ 多源数据摄取 (semantica.ingest)"]
        direction LR
        F["📄 文档文件\nPDF · DOCX · PPTX · HTML\nTXT · CSV · JSON · Excel · XML"]
        W["🌐 网络与API\n网页抓取 · RSS/Atom 订阅\n公开 RESTful API"]
        DB["🗃️ 结构化数据库\nPostgreSQL · MySQL · SQLite\nOracle · DuckDB · MongoDB"]
        CL["☁️ 云数仓与对象存储\nSnowflake · Google Drive\nElasticsearch · HuggingFace"]
        RT["⚡ 实时消息流\nKafka · RabbitMQ\nAWS Kinesis · Pulsar"]
        DV["🛠️ 开发者资产\nGit 仓库 · 邮件 IMAP/POP3\nMCP 协议资源 · Parquet · Pandas"]
    end

    %% ── 摄取调度 ─────────────────────────────────────────────────────
    F  --> FI["FileIngestor 文件摄入器"]
    W  --> WI["WebIngestor 网页摄入器"]
    DB --> DI["DBIngestor 数据库摄入器"]
    CL --> PI["ParquetIngestor / SnowflakeIngestor"]
    RT --> SI["StreamIngestor 消息流摄入器"]
    DV --> RI["RepoIngestor / EmailIngestor / MCPIngestor"]

    FI & WI & DI & PI & SI & RI --> RAW[/"📦 原始结构化/非结构化文档集合"/]

    %% ── 解析与规范化 ──────────────────────────────────────────────────
    RAW --> PRS["🔍 文档多模态解析 (semantica.parse)\nDocumentParser · StructuredDataParser\nCodeParser · WebParser · EmailParser"]

    PRS --> NRM["🧹 语义清洗与规范化 (semantica.normalize)\nTextNormalizer · EntityNormalizer\nDateNormalizer · NumberNormalizer · DataCleaner"]

    NRM --> SPL["✂️ 实体与关系感知分块 (semantica.split)\nentity_aware · relation_aware\ngraph_based · ontology_aware · hierarchical"]

    %% ── 抽取与融合 ────────────────────────────────────────────────────
    SPL --> EXT["🔬 语义抽取 (semantica.semantic_extract)\n命名实体识别 NER · 关系抽取\n事件检测 · 三元组提取 · 共指消解"]

    EXT --> CFT["⚠️ 事实冲突检测 (semantica.conflicts)\nConflictDetector · ConflictResolver · SourceTracker"]

    CFT --> DDP["🔁 实体对齐消歧与融合 (semantica.deduplication)\nDuplicateDetector · EntityMerger"]

    DDP --> KGB["🕸️ 知识图谱构建 (semantica.kg)\nGraphBuilder · EntityResolver\nBiTemporalFact 双时序事实 · 时序图查询"]

    KGB --> KG[/"🗺️ 知识图谱 (Knowledge Graph)\n实体节点 · 关系边 · 双时序事实 · 溯源信息"/]

    %% ── 认知与决策增强层 ─────────────────────────────────────────────
    KG --> ONT["本体模式工程 (semantica.ontology)\nOntologyGenerator · OntologyValidator\nOWL · SHACL · SKOS"]
    KG --> RSN["确定性演绎推理 (semantica.reasoning)\nReteEngine · DatalogReasoner\nSPARQLReasoner · ExplanationGenerator"]
    KG --> PRV["W3C 数据血缘 (semantica.provenance)\nProvenanceManager · W3C PROV-O 规范"]
    KG --> CTX["上下文与决策智能 (semantica.context)\nContextGraph · AgentContext\nDecisionRecorder · CausalChainAnalyzer · PolicyEngine"]

    ONT & RSN & PRV & CTX --> EKG[/"🗃️ 增强型企业认知图谱\n+ 本体约束 · 推理派生事实 · 数据血缘 · 决策证据链"/]

    %% ── 存储层 ────────────────────────────────────────────────────────
    EKG --> VS["向量数据库 (semantica.vector_store)\nFAISS · Qdrant · Weaviate · Milvus · Pinecone · PgVector\n混合检索 · RRF 倒数排名融合"]
    EKG --> GS["专业图数据库 (semantica.graph_store)\nNeo4j · FalkorDB · Apache AGE · Amazon Neptune · Oxigraph"]

    %% ── 输出与应用层 ──────────────────────────────────────────────────
    VS & GS --> EXP["📦 标准化导出 (semantica.export)\nRDF Turtle · JSON-LD · N-Triples · OWL · SHACL\nParquet · Cypher · GraphML · CSV · HTML"]
    VS & GS --> VIZ["📊 图谱可视化 (semantica.visualization)\nKGVisualizer · OntologyVisualizer\nEmbeddingVisualizer · TemporalVisualizer"]
    EKG --> SVC["🔌 平台服务与人机界面\nREST API · MCP Server · CLI 命令行 · Knowledge Explorer"]
```

---

## 2. 决策智能生命周期 (Decision Intelligence Lifecycle)

在 Semantica 中，AI 智能体做出的每一次决策都是具有因果拓扑结构的一等公民对象：

```mermaid
flowchart LR
    subgraph RECORD["1️⃣ 决策记录 (Record)"]
        R1["record_decision()\n业务类别 · 决策场景\n推导理由 · 判定结论\n置信度 · 关联实体"]
    end

    subgraph LINK["2️⃣ 因果链接 (Link)"]
        L1["add_causal_relationship()\n触发 · 允许\n导致 · 前置依赖"]
    end

    subgraph QUERY["3️⃣ 查询与溯源 (Query)"]
        Q1["find_similar_decisions()\n基于语义先例的判例检索"]
        Q2["trace_decision_chain()\n全路径因果血缘追溯"]
        Q3["analyze_decision_impact()\n下游级联影响域分析"]
    end

    subgraph GOVERN["4️⃣ 策略治理 (Govern)"]
        G1["check_decision_rules()\n业务规则与合规校验\n合规门禁拦截"]
    end

    subgraph AUDIT["5️⃣ 监管审计 (Audit Export)"]
        A1["W3C PROV-O · CSV · JSON\n符合金融/医疗监管要求的完整审计报告"]
    end

    RECORD -->|生成 decision_id| LINK
    LINK   -->|因果证据图谱| QUERY
    QUERY  -->|检索与分析结果| GOVERN
    GOVERN -->|已签批生效决策| AUDIT
```
