# =========================
# requirements.txt 内容
# =========================
# PyPDF2>=3.0.1
# openai>=1.30.0

import os
import json
import time
from typing import Dict, Any

import PyPDF2
from openai import OpenAI


# =========================
# 配置参数
# =========================

# PDF 文件路径（相对路径）
PDF_PATH = "./data/A case of portal vein recanalization and symptomatic heart failure.pdf"

# 输出 JSON 路径（相对路径）
OUTPUT_JSON_PATH = "./data/result.json"

# 阿里云百炼 API Key
# 获取方式：
# 1. 登录阿里云百炼平台：https://bailian.console.aliyun.com/
# 2. 创建 API Key
# 3. 将生成的 API Key 替换下面内容
API_KEY = "sk-ws-H.REYMDMX.ur3j.MEUCIQDtjIsLxsrgBenWvZt1ODNtHT_euCgyc7EQ5oka_sBaRgIgQCCLBXgxaimGNpE0Lke4O38Ertv44pH19nvBPlsj3_Q"

# 百炼兼容 OpenAI 的接口地址
BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"

# 模型名称
MODEL_NAME = "qwen-plus"


# =========================
# 初始化客户端
# =========================
client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)


# =========================
# 读取 PDF 内容
# =========================
def read_pdf(pdf_path: str) -> str:
    """
    读取 PDF 文件内容

    参数：
        pdf_path: PDF 文件路径

    返回：
        提取出的文本内容
    """
    try:
        text = ""

        with open(pdf_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)

            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        return text

    except Exception as e:
        print(f"PDF 读取失败：{e}")
        return ""


# =========================
# 调用大模型 API
# =========================
def extract_medical_entities(text: str,
                             max_retry: int = 3,
                             retry_interval: int = 3) -> Dict[str, Any]:
    """
    调用 Qwen 大模型进行医学实体抽取

    参数：
        text: 病例文本
        max_retry: 最大重试次数
        retry_interval: 重试间隔（秒）

    返回：
        JSON 格式结果
    """

    prompt = f"""
你是一位专业医学信息抽取专家，请从输入的中文病例中提取结构化医学实体信息，并严格按照指定 JSON 格式输出。

要求如下：

1. 仅提取病例中明确提到的信息，不允许推测、补充、编造或依据常识扩展。
2. 所有内容必须基于病例中的真实描述。
3. 如果某项信息不存在或未提及：
   - 字符串字段输出 ""
   - 列表字段输出 []
4. 输出内容全部使用中文。
5. 输出必须是合法、标准的 JSON，不要输出任何解释、说明、Markdown 标记或额外文字。

需要提取的实体：

1. 患者基本信息（patient_info）
- 姓名（name）
- 年龄（age）
- 性别（gender）

2. 主要症状（symptoms）
- 提取患者主诉及明确描述的症状
- 症状列表中去除重复或同义表述（比如鼻炎和鼻窦炎只保留一个）
- 输出为字符串列表

3. 既往史（medical_history）
- 提取明确提到的既往疾病史、手术史、慢性病史等，
- 既往列表中去除重复或同义表述（比如鼻炎和鼻窦炎只保留一个）
- 输出为字符串列表

4. 诊断结果（diagnosis）
- 提取医生明确给出的诊断结果
- 输出为字符串列表

5. 治疗方案（treatment）
- 提取明确实施或建议的药物治疗、手术治疗、检查治疗、护理措施等
- 输出为字符串列表

输出格式如下：

{{
  "patient_info": {{
    "name": "",
    "age": "",
    "gender": ""
  }},
  "symptoms": [],
  "medical_history": [],
  "diagnosis": [],
  "treatment": []
}}

请根据下面提供的病例内容进行抽取，并仅输出 JSON：



{text}
"""

    for attempt in range(max_retry):
        try:

            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {
                        "role": "system",
                        "content": "你是专业医学信息抽取助手，只输出 JSON。"
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0
            )

            content = response.choices[0].message.content

            # 去除 markdown 标记
            content = content.replace("```json", "").replace("```", "").strip()

            try:
                result = json.loads(content)
                return result

            except json.JSONDecodeError as e:
                print(f"JSON 解析失败：{e}")
                return {
                    "error": "JSON解析失败",
                    "raw_response": content
                }

        except Exception as e:
            print(f"API 调用失败，第 {attempt + 1} 次重试：{e}")

            if attempt < max_retry - 1:
                time.sleep(retry_interval)
            else:
                return {
                    "error": "API调用失败",
                    "message": str(e)
                }


# =========================
# 保存 JSON 文件
# =========================
def save_json(data: Dict[str, Any], output_path: str):
    """
    保存结果为 JSON 文件

    参数：
        data: JSON 数据
        output_path: 输出路径
    """
    try:
        output_dir = os.path.dirname(output_path)

        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(
                data,
                f,
                ensure_ascii=False,
                indent=4
            )

        print(f"结果已保存到：{output_path}")

    except Exception as e:
        print(f"保存 JSON 失败：{e}")


# =========================
# 主程序
# =========================
def main():
    """
    主程序入口
    """

    # 读取 PDF
    pdf_text = read_pdf(PDF_PATH)

    if not pdf_text:
        print("未读取到 PDF 内容")
        return

    # 调用大模型进行实体抽取
    result = extract_medical_entities(pdf_text)

    # 保存结果
    save_json(result, OUTPUT_JSON_PATH)


# =========================
# 程序入口
# =========================
if __name__ == "__main__":
    main()