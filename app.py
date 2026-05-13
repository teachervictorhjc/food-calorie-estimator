import os
import io
import gradio as gr
from google import genai
from google.genai import types
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

PROMPT = """請仔細分析這張圖片。

第一步：判斷圖片中是否有食物。

如果**沒有食物**，只回覆：
這個不是食物

如果**有食物**，請用繁體中文回覆以下格式：

🍽️ 食物識別結果

【食物名稱】
（列出圖片中所有可見的食物）

【熱量估算】
（每項食物的份量與熱量，例如：白飯 1碗 約 280 kcal）

【總熱量】
約 XXX～XXX kcal

【說明】
（簡短說明估算依據或注意事項）

請盡量準確估算，如份量不確定請給出合理範圍。"""


def estimate_calories(image: Image.Image) -> str:
    if image is None:
        return "請上傳一張圖片。"

    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        return "錯誤：未設定 GOOGLE_API_KEY，請在環境變數或 .env 檔案中設定。"

    try:
        client = genai.Client(api_key=api_key)

        buf = io.BytesIO()
        image.save(buf, format="JPEG")
        image_bytes = buf.getvalue()

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                types.Content(
                    role="user",
                    parts=[
                        types.Part.from_bytes(
                            data=image_bytes, mime_type="image/jpeg"
                        ),
                        types.Part.from_text(text=PROMPT),
                    ],
                )
            ],
        )
        return response.text
    except Exception as e:
        return f"發生錯誤：{type(e).__name__}: {e}"


with gr.Blocks(title="食物熱量估算器") as demo:
    gr.Markdown(
        """
        # 🍎 食物熱量估算器
        上傳一張食物照片，AI 將為您識別食物並估算熱量。
        """
    )

    with gr.Row():
        with gr.Column(scale=1):
            image_input = gr.Image(type="pil", label="上傳食物圖片", height=400)
            submit_btn = gr.Button("🔍 開始估算", variant="primary", size="lg")

        with gr.Column(scale=1):
            output_text = gr.Textbox(
                label="估算結果",
                lines=18,
                placeholder="結果將顯示在這裡...",
            )

    submit_btn.click(fn=estimate_calories, inputs=image_input, outputs=output_text)

    gr.Markdown(
        """
        ---
        **注意：** 熱量為估算值，實際熱量因食材、烹調方式及份量而異，僅供參考。
        """
    )

if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft())
