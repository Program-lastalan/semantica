# Semantica 知识图谱探索工作台 (Knowledge Explorer)

基于浏览器的全功能知识图谱可视化探索与治理工作台，专为 [Semantica](https://github.com/semantica-agi/semantica) 平台设计。支持实时力导向拓扑漫游、时序演化时间轴回溯、因果决策链审计、实体对齐消歧比对，以及可视化 SKOS/SHACL 本体建模。前端基于 React 19 + Sigma.js 构建，已全面支持专业学术化中文界面。

[English Document](README.md) &nbsp;·&nbsp; [返回项目主页](../README_ZH.md)

---

## 💻 环境要求

| 依赖项 | 最低版本要求 | 推荐版本 |
| :--- | :--- | :--- |
| **Python** | 3.8+ | 3.10 / 3.11 |
| **Node.js**（仅源码开发模式需要） | 18.x+ | 20.x / 22.x |
| **npm**（仅源码开发模式需要） | 9.x+ | 10.x+ |

---

## 🚀 运行探索工作台的两种方式

### 方式 A：通过 Pip 直接运行（推荐终端用户）

安装包含 Explorer 扩展的 Python 包。打包好的静态前端资源已内置于 Wheel 包中，**无需安装 Node.js 或前端编译环境**。

```bash
pip install "semantica[explorer]"
```

指定任意图谱 JSON 文件启动看板：

```bash
semantica-explorer --graph my_graph.json
```

服务将在 `http://127.0.0.1:8000` 启动，并自动在你的默认浏览器中打开中文交互界面。

#### 命令行常用参数：

| 参数 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `--graph` / `-g` | *(必填)* | 目标图谱 JSON 文件路径 |
| `--port` / `-p` | `8000` | 服务监听端口号 |
| `--host` | `127.0.0.1` | 绑定主机 IP（本地访问建议保持 `127.0.0.1`） |
| `--no-browser` | 默认打开 | 启动后不自动唤起系统浏览器 |

```bash
# 指定自定义端口启动
semantica-explorer --graph my_graph.json --port 8080

# 或通过 Python 模块调用
python -m semantica.explorer --graph my_graph.json
```

---

### 方式 B：从源码运行与二次开发（面向开发者）

此模式下 React 前端开发服务器（Vite）支持热重载（HMR），代码修改后无需重新打包即可实时在浏览器生效。

#### 第一步：克隆仓库
```bash
git clone https://github.com/Program-lastalan/semantica.git
cd semantica
git checkout feature/chinese-localization
```

#### 第二步：安装 Python 依赖
```bash
pip install -e ".[explorer]"
```

#### 第三步：安装前端依赖与打包
```bash
cd explorer
npm install
npm run build
```

#### 第四步：启动后端服务
在项目根目录运行：
```powershell
d:\生活\semantica\.venv\Scripts\uvicorn.exe semantica.explorer.app:app --reload --reload-dir "d:\生活\semantica" --port 8000
```
访问 `http://127.0.0.1:8000/` 即可实时进行二次开发与调试。

---

## 🧩 6 大核心工作区介绍

1. **🕸️ 知识图谱探索 (Graph Explorer)**：
   - 核心拓扑画布，支持实体力导向排布、度中心性、社区发现、链路预测与时序演化时间轴。
2. **🔎 语义分析与查询 (SPARQL Workspace)**：
   - 内置 SPARQL 1.1 语法高亮代码编辑器、快捷查询模版库，支持一键执行查询并导出 CSV 表格。
3. **⚖️ 决策证据链 (Decision Workspace)**：
   - 可视化审计每项决策实体的因果推导步骤、审核状态（已核准/已驳回/待复核）与元数据。
4. **🔁 知识增强与融合 (Diff & Merge / Dedup)**：
   - 相似度智能排查疑似重复实体，并排比对字段属性差异，一键完成实体对齐消歧与关系边重定向。
5. **📜 图谱治理与血缘 (Lineage & Overview)**：
   - 基于 W3C PROV-O 标准的数据血缘拓扑生成、图谱拓扑密度统计与高度数核心实体排行。
6. **📚 本体与概念中心 (Ontology & Vocabulary Hub)**：
   - SKOS 受控词表层级树浏览、同义词管理、.ttl/.rdf 文件导入与 SHACL 语义约束校验。

---

## 🔒 安全与认证配置

- **生产环境 API Key 认证**：
  在生产部署时，设置环境变量 `SEMANTICA_API_KEY=你的安全密钥`，客户端需在请求头携带 `X-API-Key`；未配置时受保护接口将默认返回 503。
- **本地匿名开发模式**：
  在本地开发调试时，可设置 `SEMANTICA_ALLOW_ANONYMOUS=true` 允许免鉴权访问本地接口。
