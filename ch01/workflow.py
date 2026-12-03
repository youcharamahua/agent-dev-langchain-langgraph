"""第一周：本地 BGE 检索和可选的 OpenAI 兼容聊天 API。"""
import os
from pathlib import Path

import torch
from langchain_core.runnables import RunnableLambda
from openai import OpenAI
from transformers import AutoModel, AutoTokenizer

MODEL_DIR = Path(__file__).resolve().parents[1] / "models" / "bge-small-zh-v1.5"
NOTES = {
    "S1": "第一周编程练习提交 practice.ipynb，保留运行结果和两句观察。",
    "S2": "课堂借用相机的地点是实验楼 302，归还时间是周五下午四点。",
    "S3": "研讨课阅读材料放在课程主页的资料区，课前阅读第二节。",
}


def chat(messages):
    """配置 CHAT_MODEL 和 OPENAI_API_KEY 后才会发送请求。"""
    client = OpenAI(timeout=30, max_retries=1)
    result = client.chat.completions.create(model=os.environ["CHAT_MODEL"], messages=messages)
    return result.choices[0].message.content


class Retriever:
    def __init__(self, directory=MODEL_DIR, notes=None):
        self.notes = dict(NOTES if notes is None else notes)
        self.tokenizer = AutoTokenizer.from_pretrained(directory, local_files_only=True)
        self.model = AutoModel.from_pretrained(directory, local_files_only=True).eval()
        self.vectors = self.encode(list(self.notes.values()))

    @torch.inference_mode()
    def encode(self, texts):
        tokens = self.tokenizer(texts, padding=True, truncation=True, max_length=512, return_tensors="pt")
        cls = self.model(**tokens).last_hidden_state[:, 0]
        return torch.nn.functional.normalize(cls, dim=1)

    def search(self, question, k=2):
        query = self.encode(["为这个句子生成表示以用于检索相关文章：" + question])
        scores = (self.vectors @ query.T).flatten()
        ids = list(self.notes)
        return [(ids[i], self.notes[ids[i]], round(scores[i].item(), 3))
                for i in scores.argsort(descending=True)[:k].tolist()]


def make_workflow(retriever, use_api=False, k=2):
    def retrieve(question):
        return {"question": question, "hits": retriever.search(question, k)}

    def prompt(state):
        context = "\n".join(f"[{key}] {text}" for key, text, _ in state["hits"])
        messages = [{"role": "system", "content": "仅根据给定资料作答，每项结论注明来源编号。资料不足时写资料不足。"},
                    {"role": "user", "content": f"资料：\n{context}\n问题：{state['question']}"}]
        return {**state, "messages": messages}

    def answer(state):
        return {**state, "answer": chat(state["messages"]) if use_api else None}

    return RunnableLambda(retrieve) | RunnableLambda(prompt) | RunnableLambda(answer)
