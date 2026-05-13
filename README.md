---
title: Food Calorie Estimator
emoji: 🍎
colorFrom: green
colorTo: orange
sdk: gradio
sdk_version: 6.14.0
python_version: '3.12'
app_file: app.py
pinned: false
license: mit
---

# 🍎 食物熱量估算器

上傳食物照片，使用 Google Gemini 2.0 Flash AI 識別食物並估算熱量。

## 功能

- 自動識別圖片中的食物種類
- 估算每項食物的熱量（kcal）
- 計算整體總熱量範圍
- 非食物圖片會直接告知

## 設定（自行部署）

在 Hugging Face Space 的 **Settings → Variables and secrets** 中新增：

| Secret 名稱 | 說明 |
|---|---|
| `GOOGLE_API_KEY` | Google AI Studio API Key |

## 本機執行

```bash
# 安裝 uv（Windows PowerShell）
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# 建立 venv 並安裝依賴
uv venv
uv sync

# 複製並填入 API Key
copy .env.example .env

# 啟動
uv run app.py
```

## 免責聲明

熱量為 AI 估算值，僅供參考，不作為醫療或營養建議。
