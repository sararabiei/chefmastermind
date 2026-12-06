import os
# Imports the built-in 'os' module to interact with operating system environments and file paths.

from typing import List, Dict, Any, Generator
# Imports type hinting annotations List, Dict, Any, Generator from 'typing' for clean type specifications.

from langchain_openai import ChatOpenAI
# Imports 'ChatOpenAI' from 'langchain_openai' to connect to OpenAI-compatible API routers like OmniRoute.

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
# Imports message abstractions SystemMessage, HumanMessage, AIMessage from 'langchain_core.messages'.

from config import SYSTEM_PROMPT, DEFAULT_MODEL, OMNIROUTE_BASE_URL, OMNIROUTE_API_KEY
# Imports configuration settings SYSTEM_PROMPT, DEFAULT_MODEL, OMNIROUTE_BASE_URL, and OMNIROUTE_API_KEY from config.py.

from tools import RecipeSearchTool, PortionScalerTool, DietaryAdjusterTool, CulinaryScienceTool, NutritionalCalculatorTool
# Imports custom culinary tool classes from tools.py.


class RecipeAgent:
# Defines the main Agent class that orchestrates culinary logic, tool integration, and OmniRoute LLM responses.

    def __init__(self, api_key: str = None, base_url: str = None, model_name: str = DEFAULT_MODEL):
    # Initializes the RecipeAgent instance with optional custom API key, base URL, and model selection.
        self.api_key = api_key or OMNIROUTE_API_KEY
        # Assigns the provided API key or defaults to OMNIROUTE_API_KEY from environment variables.

        self.base_url = base_url or OMNIROUTE_BASE_URL
        # Assigns the provided base URL or defaults to OMNIROUTE_BASE_URL (http://localhost:20128/v1).

        self.model_name = model_name or DEFAULT_MODEL
        # Assigns the provided model name or defaults to 'openrouter/auto'.

        self.search_tool = RecipeSearchTool()
        # Instantiates the web search tool for looking up authentic recipe information via Tavily AI.

        self.llm = self._initialize_llm()
        # Calls helper method to construct and initialize the ChatOpenAI client targeting OmniRoute.

    def _initialize_llm(self) -> ChatOpenAI:
    # Internal helper method to instantiate and validate the ChatOpenAI client for OmniRoute.
        if not self.api_key:
        # Checks if no OmniRoute API key was provided.
            raise ValueError("OmniRoute API Key is missing. Please set OMNIROUTE_API_KEY in .env or provide it in the UI.")
            # Raises a ValueError alerting the user that an API key is required.

        return ChatOpenAI(
        # Returns an initialized ChatOpenAI object pointed to OmniRoute's base URL.
            openai_api_base=self.base_url,
            # Specifies OmniRoute's local endpoint URL (e.g. http://localhost:20128/v1).
            openai_api_key=self.api_key,
            # Specifies the OmniRoute router API key for authentication.
            model_name=self.model_name,
            # Specifies the target model routing alias (e.g., 'openrouter/auto').
            temperature=0.3,
            # Sets model temperature to 0.3 for consistent, reliable, and precise culinary output.
            max_tokens=4096,
            # Sets the maximum response length to 4096 tokens to allow detailed recipes.
            streaming=True
            # Enables response streaming for real-time output in the web application.
        )
        # Ends ChatOpenAI instantiation.


    def generate_recipe(
        self,
        dish_query: str,
        eaters: int = 4,
        dietary_restrictions: List[str] = None,
        chat_history: List[Dict[str, str]] = None
    ) -> Generator[str, None, None]:
    # Generates a complete, authentic recipe response streaming generator given user request details.
        dietary_restrictions = dietary_restrictions or []
        # Normalizes dietary_restrictions list to empty list if None was passed.

        chat_history = chat_history or []
        # Normalizes chat_history list to empty list if None was passed.

        scaling_notes = PortionScalerTool.adjust_cooking_notes(eaters)
        # Fetches portion scaling advice and cookware recommendations based on the target number of eaters.

        search_context = ""
        # Initializes search_context string variable to store search background information.

        if dish_query and len(dish_query.strip()) > 2:
        # Checks if dish_query is a non-empty string.
            search_context = self.search_tool.search_recipe_ideas(dish_query)
            # Performs web search for authentic versions and regional secrets of the requested dish.

        dietary_context = ""
        # Initializes dietary_context string to hold substitution recommendations.

        if dietary_restrictions:
        # Checks if dietary restrictions were specified by the user.
            subs_list = []
            # Initializes list to collect dietary substitution rules.

            for restriction in dietary_restrictions:
            # Iterates through each selected dietary restriction string.
                subs = DietaryAdjusterTool.get_substitutions(restriction)
                # Retrieves substitution map dictionary for the current restriction.

                if subs:
                # Checks if substitution mappings exist for this restriction.
                    subs_list.append(f"Substitutions for {restriction}: {subs}")
                    # Appends formatted substitution text to subs_list.

            dietary_context = "\n".join(subs_list)
            # Joins all substitution rules into a single context string separated by newlines.

        messages = [
        # Constructs the list of messages sent to the Groq LLM model.
            SystemMessage(content=SYSTEM_PROMPT)
            # Appends the system prompt defining the agent's Michelin-star culinary persona.
        ]
        # Ends initial message list array setup.

        for msg in chat_history:
        # Loops over prior user-assistant message turns in chat history.
            if msg.get("role") == "user":
            # Checks if the message was sent by the user.
                messages.append(HumanMessage(content=msg.get("content", "")))
                # Converts and appends user message to HumanMessage instance.

            elif msg.get("role") == "assistant":
            # Checks if the message was generated by the assistant.
                messages.append(AIMessage(content=msg.get("content", "")))
                # Converts and appends assistant message to AIMessage instance.

        prompt_details = f"""
USER REQUEST DETAILS:
- Requested Dish/Prompt: "{dish_query}"
- Target Number of Eaters: {eaters} people
- Dietary Restrictions: {', '.join(dietary_restrictions) if dietary_restrictions else 'None'}

AGENT TOOL CONTEXT:
- Batch Scaling Advice: {scaling_notes}
- Authentic Recipe Web Knowledge:
{search_context}
- Dietary Substitutions Matrix:
{dietary_context if dietary_context else 'No special dietary substitutions required.'}

INSTRUCTIONS FOR THE CHEF AGENT:
1. Provide the absolute BEST, authentic, and most successful recipe for "{dish_query}".
2. Scale all ingredients EXACTLY for {eaters} eaters.
3. Incorporate the batch scaling advice into the step-by-step instructions. Do NOT mention, specify, or recommend any pot, pan, dish, or bowl sizes at all, as the user will select their own cookware.
4. BALANCED & FOOLPROOF STEP RULE:
   - Provide 5 to 6 clear numbered main steps.
   - Each step should be 2-3 concise, practical sentences starting with a bold action verb (e.g. **1. Prep & Chop:**, **2. Sear & Brown:**, **3. Emulsify & Sauce:**).
   - Ensure all crucial culinary details are included: exact heat settings (medium-high, low simmer), exact minutes, and visual browning cues (e.g. "until glossy and clinging to pasta").
   - Eliminate filler fluff and narrative story paragraphs so the user gets complete, clear, and actionable steps without wasting time.
5. Include culinary science tips and recommended wine/beverage pairing.
6. Format cleanly using Markdown with clear header icons.
"""
        # Formats the structured prompt payload combining user preferences and tool contexts.

        messages.append(HumanMessage(content=prompt_details))
        # Appends the formatted prompt details as the final HumanMessage in the conversation.

        for chunk in self.llm.stream(messages):
        # Calls the streaming interface on the ChatGroq model yielding chunks as they are generated.
            if hasattr(chunk, 'content') and chunk.content:
            # Checks if the generated chunk object contains non-empty text content.
                yield chunk.content
                # Yields each text snippet chunk to enable real-time streaming in the web UI.
