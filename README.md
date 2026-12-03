# 智能体开发 · 14 章计划（讨论稿）

用一个本地资料问答助手贯穿课程。前六章掌握 LangChain 的模型与工具，随后用 LangGraph 控制工作流的执行与恢复。

每章先读 handout.pdf，再在 practice.ipynb 中按题号作答。当前 PDF 为讲稿样张，正式任务在方案确认后编写。

| 章 | 主题 | 拟练习的能力 |
|---|---|---|
| [01](ch01/) | 模型与消息 | 用不同角色的消息调用聊天模型，检查响应和调用元数据 |
| [02](ch02/) | 工具与参数 | 把资料查询函数包装成工具，验证参数类型与异常输入 |
| [03](ch03/) | 第一个 LangChain 智能体 | 用 create_agent 接入工具，追踪模型、工具和最终回答的调用顺序 |
| [04](ch04/) | 结构化输出 | 定义摘要与来源字段，检查模型输出能否通过校验 |
| [05](ch05/) | 检索与引用 | 对本地文档分块检索，逐条核对回答中的证据 |
| [06](ch06/) | 对话上下文与中间件 | 在多轮任务中裁剪消息，检查早期关键信息是否保留 |
| [07](ch07/) | LangGraph 的状态、节点与边 | 把检索和回答拆成节点，记录每一步读写的字段 |
| [08](ch08/) | 条件路由与循环 | 为证据不足的查询增加改写分支，设计循环退出条件 |
| [09](ch09/) | 并行分支与合并 | 同时搜索两组资料，用合并规则保留双方结果 |
| [10](ch10/) | 检查点与会话隔离 | 恢复一次中断的会话，检查另一会话的独立性 |
| [11](ch11/) | 人工审核与恢复执行 | 在草稿发布前暂停，根据审核结果决定继续或退回 |
| [12](ch12/) | 子图与任务分工 | 将检索和审稿封装为子图，约定交接字段 |
| [13](ch13/) | 流式事件与回归评测 | 用节点事件定位失败，统计固定用例的工具选择与引用准确率 |
| [14](ch14/) | 综合练习：资料问答助手 | 串联检索、审核与恢复，复测一次流程变更的影响 |

参考资料　[LangChain](https://docs.langchain.com/oss/python/langchain/overview) · [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)

## 编辑与编译

在 Jupyter 中打开章节的 practice.ipynb。编辑 handout.tex 后，在仓库根目录用带中文宏包的 TeX Live 编译。以第 1 章为例：

~~~sh
xelatex -halt-on-error -output-directory=ch01 ch01/handout.tex
~~~

仓库内的文档类来自 [ElegantPaper](https://github.com/ElegantLaTeX/ElegantPaper/tree/40275032d6e3073e658038de30a98e1b4785f052)，随附[原许可证](ElegantPaper-LICENSE.txt)。
