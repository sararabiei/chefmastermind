# 👨‍🍳 Chef Mastermind — Agentic AI Recipe Chatbot

Welcome to **Chef Mastermind**, a state-of-the-art Agentic AI Culinary Assistant designed to provide users with the **absolute best, most authentic, successful, and original food recipes**, dynamically scaled to any number of eaters and customized to dietary restrictions.

This project is built following modern agentic AI design patterns inspired by the repository suite of [Krish Naik (krishnaik06)](https://github.com/krishnaik06?tab=repositories), combining tool orchestration, state management, real-time Tavily AI web search, and multi-model router LLM inference via **OmniRoute**.

---

## 🌟 Key Features

- 👥 **Dynamic Eater Scaling**: Ingredient quantities and cookware recommendations automatically scale whether you are cooking for 1 person or 50 people.
- 🔀 **OmniRoute Multi-Model Router**: Connected to your local OmniRoute server (`http://localhost:20128/v1`) for token efficiency, model fallbacks, and multi-provider model routing.
- 🥇 **Authenticity & Originality**: Uses real-time Tavily AI search combined with culinary science principles (Maillard reaction, emulsification, rests) to give authentic regional recipes.
- 🥗 **Dietary Safety & Adjustments**: Adapts recipes seamlessly for Vegan, Gluten-Free, Keto, Dairy-Free, Low-Carb, Halal, or Kosher requirements without sacrificing flavor.
- 💻 **Interactive Localhost Web Site**: Built with Streamlit, providing real-time streaming output, preset buttons, chat history, interactive 2-button kitchen timers, and downloadable Markdown recipes.
- 📖 **Line-by-Line Commented Codebase**: Every single line of code across all python files has detailed comments written directly below it to make the codebase a clear educational resource.

---

## 🛠️ Complete Tools Inventory

The chatbot utilizes specialized tools located in `tools.py` to augment the LLM's capabilities:

| Tool Name | Tool Purpose & Implementation |
| :--- | :--- |
| 🔍 **`RecipeSearchTool`** | Uses **Tavily AI Search API** (`tavily-python`) to perform live, AI-optimized web searches for authentic regional preparation methods, secret ingredient techniques, and historical origins of dishes. |
| 📐 **`PortionScalerTool`** | Calculates precise scaling multipliers between baseline recipe servings and target eater counts. Generates cookware advice (pan sizes, batch cooking strategies, boiling time adjustments). |
| 🥦 **`DietaryAdjusterTool`** | Provides exact ingredient substitution matrices (e.g. replacing dairy heavy cream with cashew cream, flour with 1:1 GF flour, soy sauce with tamari) based on user selections. |
| 🧪 **`CulinaryScienceTool`** | Supplies chemical and physical cooking insights (emulsification using starchy pasta water, Maillard reaction browning, meat resting physics) to guarantee recipe success. |
| 📊 **`NutritionalCalculatorTool`** | Estimates per-serving macro nutritional breakdowns (calories, protein, carbohydrates, healthy fats, fiber) scaled for target eater counts. |
| ⏱️ **Interactive Kitchen Timer** | Client-side 2-button timer widget (Start/Pause toggle + Reset) that runs smoothly without blurring the main recipe text. |

---

## 🤖 Complete Models & Frameworks Inventory

### 🧠 LLM Engine & API Router
- **OmniRoute Router**: OpenAI-compatible router gateway (`http://localhost:20128/v1`).
- **OmniRoute API Key**: Configured in `.env` (`OMNIROUTE_API_KEY=sk-5cd9badccc903745-5bc490-cde1ae79`).
- **Tavily Search API Key**: Configured in `.env` (`TAVILY_API_KEY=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`).

### 📦 LLM Models Supported via OmniRoute
1. **`openrouter/auto`** *(Default & Recommended)*: Automatically routes queries to the optimal free LLM available.
2. **`groq/openai/gpt-oss-120b`**: High-capacity Meta model routed through Groq.
3. **`groq/llama-3.3-70b-versatile`**: Flagship Llama model on Groq.
4. **`groq/qwen/qwen3.6-27b`**: Qwen model routed through Groq.
5. **`openrouter/google/gemini-2.0-flash-exp:free`**: OpenRouter free Gemini 2.0 Flash model.
6. **`unc/qwen3.6:27b`**: Uncensored Qwen model routing.
7. **`openrouter/openrouter/free`**: OpenRouter free-tier model cluster.

### 🐍 Python Libraries & Frameworks
- `langchain-openai` (`>=0.1.0`): Connects LangChain to OpenAI-compatible custom routers like OmniRoute.
- `streamlit` (`>=1.30.0`): Interactive web dashboard framework hosted locally (`http://localhost:8501`).
- `tavily-python` (`>=0.3.0`): Official Tavily Search API client for AI-optimized web context extraction.
- `langchain` (`>=0.2.0`): LLM prompt template management and message abstractions (`SystemMessage`, `HumanMessage`, `AIMessage`).
- `python-dotenv` (`>=1.0.0`): Environment variable loader.
- `pydantic` (`>=2.0.0`): Data validation and typing.

---

## 📁 Project Directory Structure

```
recipe chatbot/
│
├── .env                  # Environment file storing OmniRoute Base URL & API Key, Tavily API Key
├── requirements.txt      # List of Python dependencies (langchain-openai, tavily-python, streamlit, etc.)
├── config.py             # Global configuration, OmniRoute router settings, model list, system prompt (line-by-line commented)
├── tools.py              # Culinary tools: Tavily search, portion scaler, dietary adjuster (line-by-line commented)
├── agent.py              # RecipeAgent orchestration class & streaming ChatOpenAI logic (line-by-line commented)
├── app.py                # Streamlit localhost web application & UI (line-by-line commented)
└── description.md        # Comprehensive system documentation
```

---

## 🚀 How to Run the Website on Localhost

1. **Verify Environment Setup**:
   Ensure all Python packages are installed:
   ```bash
   pip install -r requirements.txt
   ```

2. **Ensure OmniRoute Server is Running**:
   Confirm your OmniRoute server is active on `http://localhost:20128/v1`.

3. **Launch the Streamlit Web Server**:
   Run the application from the project root directory:
   ```bash
   streamlit run app.py
   ```

4. **Access in Browser**:
   Open your web browser and navigate to:
   ```
   http://localhost:8501
   ```

5. **Using the Chatbot**:
   - Select your desired **OmniRoute Model Alias** in the sidebar (default: `openrouter/auto`).
   - Adjust the **Number of Eaters** slider in the sidebar.
   - Select any **Dietary Restrictions** if needed.
   - Click one of the **Quick Presets** or type any custom dish request into the chat box.
   - Use the **Kitchen Timer** in the sidebar during cooking steps!
   - Click **Download Scaled Recipe (.md)** to save the full recipe locally.
