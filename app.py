import os
# Imports the built-in 'os' module to interact with environment variables and filesystem operations.

import time
# Imports the 'time' module to manage delays and kitchen countdown timers.

import streamlit as st
# Imports the Streamlit framework as 'st' to construct the web user interface on localhost.

from config import GROQ_API_KEY, AVAILABLE_MODELS, DEFAULT_MODEL
# Imports configuration variables GROQ_API_KEY, AVAILABLE_MODELS, and DEFAULT_MODEL from config.py.

from agent import RecipeAgent
# Imports the RecipeAgent orchestration class from agent.py.


st.set_page_config(
# Sets up the basic page metadata and layout configuration for the Streamlit web application.
    page_title="Chef Mastermind - Agentic Recipe Assistant",
    # Defines the browser tab title.
    page_icon="👨‍🍳",
    # Defines the browser tab emoji icon.
    layout="wide",
    # Sets page layout to 'wide' mode for enhanced dashboard presentation.
    initial_sidebar_state="expanded"
    # Configures the sidebar to be open by default when the user loads the page.
)
# Ends page configuration function call.


st.markdown("""
<style>
    .main-title {
        font-size: 2.6rem;
        font-weight: 800;
        color: #FF5722;
        text-align: center;
        margin-bottom: 0px;
    }
    .sub-title {
        font-size: 1.1rem;
        color: #666666;
        text-align: center;
        margin-bottom: 25px;
    }
    .stChatMessage {
        border-radius: 12px;
        padding: 10px;
        margin-bottom: 10px;
    }
    .preset-btn {
        margin: 4px;
    }
</style>
""", unsafe_allow_html=True)
# Injects custom CSS styles to give the web application a polished culinary visual design.


if "messages" not in st.session_state:
# Checks if the message history list exists in Streamlit session state.
    st.session_state.messages = []
    # Initializes an empty list to store chat messages across rerenders.


from config import OMNIROUTE_API_KEY, OMNIROUTE_BASE_URL, AVAILABLE_MODELS, DEFAULT_MODEL
# Imports configuration variables OMNIROUTE_API_KEY, OMNIROUTE_BASE_URL, AVAILABLE_MODELS, and DEFAULT_MODEL from config.py.


if "messages" not in st.session_state:
# Checks if the message history list exists in Streamlit session state.
    st.session_state.messages = []
    # Initializes an empty list to store chat messages across rerenders.


if "api_key" not in st.session_state:
# Checks if the OmniRoute API key is initialized in session state.
    st.session_state.api_key = OMNIROUTE_API_KEY
    # Sets initial session API key from OMNIROUTE_API_KEY environment variable.


with st.sidebar:
# Opens a context manager block for adding UI controls to the left sidebar.

    st.image("https://img.icons8.com/color/96/chef-hat.png", width=80)
    # Renders a chef hat icon image at the top of the sidebar.

    st.title("⚙️ Kitchen Controls")
    # Displays sidebar header title with settings icon.

    if st.session_state.api_key:
    # Checks if a valid OmniRoute API key is loaded in session state.
        st.success("🟢 OmniRoute Router: Active")
        # Displays secure green badge indicating OmniRoute router is connected.
    else:
    # Handles case where no OmniRoute API key was found in environment.
        st.warning("⚠️ No OmniRoute Key Detected")
        # Displays warning badge indicating router key is missing.

    with st.expander("🔑 Change / Override OmniRoute Key"):
    # Collapsible expander section for optionally entering a custom OmniRoute API key.
        custom_key = st.text_input(
        # Renders password-masked input box for optional API key entry.
            "Enter New OmniRoute Key:",
            # Input field label.
            type="password",
            # Masks typed characters securely.
            placeholder="sk-..."
            # Shows placeholder example string without prefilling secret key.
        )
        # Stores input value in variable.

        if custom_key:
        # Checks if user typed a new key.
            st.session_state.api_key = custom_key
            # Updates session state key with user's new key.
            st.success("OmniRoute API key updated!")
            # Displays confirmation message.


    selected_model = st.selectbox(
    # Renders a dropdown select box for choosing which OmniRoute model alias to execute.
        "Select OmniRoute Model Alias:",
        # Selectbox label.
        options=AVAILABLE_MODELS,
        # List of available models from config.py.
        index=0
        # Sets default selected item to index 0 ('openrouter/auto').
    )
    # Stores selected model name in variable.


    st.divider()
    # Draws a horizontal divider line in the sidebar.

    st.header("👥 Eaters & Portions")
    # Displays subheader for portion and eater count configuration.

    eaters_count = st.number_input(
    # Renders a numeric input box for setting target number of diners.
        "Number of Eaters:",
        # Field label.
        min_value=1,
        # Sets minimum allowed eater count to 1.
        max_value=100,
        # Sets maximum allowed eater count to 100.
        value=4,
        # Sets default value to 4 eaters.
        step=1
        # Step increment per click set to 1.
    )
    # Assigns numeric value to 'eaters_count'.

    dietary_options = st.multiselect(
    # Renders a multi-select dropdown for dietary preferences and safety restrictions.
        "Dietary Restrictions:",
        # Dropdown label.
        options=["Vegan", "Vegetarian", "Gluten-Free", "Keto", "Dairy-Free", "Low-Carb", "Halal", "Kosher"],
        # Available options list.
        default=[]
        # Defaults to no initial selections.
    )
    # Stores selected options list in 'dietary_options'.

    st.divider()
    # Draws a horizontal divider line in the sidebar.

    st.header("⏱️ Kitchen Timer")
    # Displays header for built-in interactive kitchen timer tool.

    timer_component_code = """
    <div style="background-color: var(--secondary-background-color, #f0f2f6); color: var(--text-color, #31333f); border: 1px solid rgba(128,128,128,0.25); border-radius: 12px; padding: 16px; text-align: center; font-family: system-ui, -apple-system, sans-serif; box-shadow: 0 2px 8px rgba(0,0,0,0.06);">
        <div style="font-size: 2.5rem; font-weight: 800; color: #FF5722; font-family: monospace; letter-spacing: 2px;" id="timer-display">05:00</div>
        
        <div style="margin: 10px 0; display: flex; align-items: center; justify-content: center; gap: 8px;">
            <label style="font-size: 0.85rem; color: var(--text-color, #555555); font-weight: 500;">Duration: </label>
            <input type="number" id="timer-input" value="5" min="1" max="180" style="width: 55px; padding: 4px 6px; border-radius: 6px; border: 1px solid rgba(128,128,128,0.4); text-align: center; background-color: var(--background-color, #ffffff); color: var(--text-color, #31333f); font-size: 0.95rem; font-weight: 700;" />
            <span style="font-size: 0.85rem; color: var(--text-color, #555555);">min</span>
        </div>

        <div style="display: flex; gap: 8px; margin-top: 12px;">
            <button id="toggle-btn" onclick="toggleTimer()" style="flex: 2; background-color: #FF5722; color: #ffffff; border: none; padding: 8px 14px; border-radius: 8px; cursor: pointer; font-weight: 700; font-size: 0.9rem; transition: background-color 0.2s ease;">▶️ Start</button>
            <button id="reset-btn" onclick="resetTimer()" style="flex: 1; background-color: var(--background-color, #ffffff); color: var(--text-color, #31333f); border: 1px solid rgba(128,128,128,0.4); padding: 8px 12px; border-radius: 8px; cursor: pointer; font-weight: 600; font-size: 0.85rem; transition: background-color 0.2s ease;">🔄 Reset</button>
        </div>

        <div id="timer-status" style="margin-top: 10px; font-size: 0.8rem; color: var(--text-color, #666666); font-weight: 500; min-height: 18px;">Ready</div>
    </div>

    <script>
        var timerInterval = null;
        var remainingSeconds = 300;
        var isRunning = false;

        function updateDisplay() {
            var mins = Math.floor(remainingSeconds / 60);
            var secs = remainingSeconds % 60;
            var formattedMins = mins < 10 ? "0" + mins : mins;
            var formattedSecs = secs < 10 ? "0" + secs : secs;
            document.getElementById("timer-display").innerText = formattedMins + ":" + formattedSecs;
        }

        function toggleTimer() {
            var toggleBtn = document.getElementById("toggle-btn");
            var status = document.getElementById("timer-status");

            if (isRunning) {
                clearInterval(timerInterval);
                isRunning = false;
                toggleBtn.innerText = "▶️ Resume";
                toggleBtn.style.backgroundColor = "#FF5722";
                status.innerText = "⏸️ Timer Paused";
                status.style.color = "#FF9800";
            } else {
                if (remainingSeconds <= 0) {
                    var inputMins = parseInt(document.getElementById("timer-input").value) || 5;
                    remainingSeconds = inputMins * 60;
                }
                isRunning = true;
                toggleBtn.innerText = "⏸️ Pause";
                toggleBtn.style.backgroundColor = "#FF9800";
                status.innerText = "⏳ Cooking in Progress...";
                status.style.color = "#4CAF50";

                timerInterval = setInterval(function() {
                    if (remainingSeconds > 0) {
                        remainingSeconds--;
                        updateDisplay();
                    } else {
                        clearInterval(timerInterval);
                        isRunning = false;
                        toggleBtn.innerText = "▶️ Start";
                        toggleBtn.style.backgroundColor = "#FF5722";
                        status.innerText = "🔔 Time's Up! Step Complete!";
                        status.style.color = "#FF5722";
                    }
                }, 1000);
            }
        }

        function resetTimer() {
            clearInterval(timerInterval);
            isRunning = false;
            var inputMins = parseInt(document.getElementById("timer-input").value) || 5;
            remainingSeconds = inputMins * 60;
            updateDisplay();
            var toggleBtn = document.getElementById("toggle-btn");
            toggleBtn.innerText = "▶️ Start";
            toggleBtn.style.backgroundColor = "#FF5722";
            var status = document.getElementById("timer-status");
            status.innerText = "Ready";
            status.style.color = "var(--text-color, #666666)";
        }

        document.getElementById("timer-input").addEventListener("change", function() {
            if (!isRunning) {
                resetTimer();
            }
        });
    </script>
    """
    # Defines client-side HTML and JavaScript code for the 2-button interactive timer widget.

    st.components.v1.html(timer_component_code, height=195)
    # Embeds the non-blocking timer component directly into the sidebar iframe.



    st.divider()
    # Draws a horizontal divider line in the sidebar.

    if st.button("🗑️ Clear Chat History"):
    # Renders button allowing user to wipe chat history and start fresh.
        st.session_state.messages = []
        # Resets session state message list to empty list.

        st.rerun()
        # Reruns the Streamlit application to update the UI instantly.


st.markdown('<div class="main-title">👨‍🍳 Chef Mastermind</div>', unsafe_allow_html=True)
# Displays stylized main title heading for the website.

st.markdown('<div class="sub-title">Agentic AI Culinary Master — Authentic Recipes Perfectly Scaled for Your Eaters</div>', unsafe_allow_html=True)
# Displays stylized subtitle description.


st.subheader("✨ Popular Quick Presets")
# Displays subheader for quick suggestion buttons.

col1, col2, col3, col4 = st.columns(4)
# Divides the prompt preset section into 4 equal columns.

preset_prompt = None
# Initializes preset_prompt variable to store clicked preset text.

with col1:
# Enters column 1 container context.
    if st.button("🇮🇹 Carbonara for 4"):
    # Renders quick button for Italian Spaghetti Carbonara for 4.
        preset_prompt = "Authentic Spaghetti Carbonara"
        # Sets preset prompt text.

with col2:
# Enters column 2 container context.
    if st.button("🇮🇳 Butter Chicken for 6"):
    # Renders quick button for Indian Butter Chicken for 6.
        preset_prompt = "Authentic Indian Butter Chicken (Murgh Makhani)"
        # Sets preset prompt text.

with col3:
# Enters column 3 container context.
    if st.button("🇫🇷 Beef Bourguignon for 8"):
    # Renders quick button for French Beef Bourguignon for 8.
        preset_prompt = "Classic French Beef Bourguignon"
        # Sets preset prompt text.

with col4:
# Enters column 4 container context.
    if st.button("🇯🇵 Tonkotsu Ramen for 2"):
    # Renders quick button for Japanese Tonkotsu Ramen for 2.
        preset_prompt = "Authentic Japanese Tonkotsu Ramen"
        # Sets preset prompt text.


for message in st.session_state.messages:
# Loops over past conversation messages in session state to render chat transcript.
    with st.chat_message(message["role"]):
    # Opens chat bubble container corresponding to sender role ('user' or 'assistant').
        st.markdown(message["content"])
        # Renders markdown content of message inside the chat bubble.


user_input = st.chat_input("Ask Chef Mastermind for any recipe or culinary advice...")
# Renders chat input box at bottom of page for user text entry.

prompt_to_process = user_input or preset_prompt
# Selects either user input text or clicked preset prompt for processing.


if prompt_to_process:
# Checks if user has provided a prompt string.

    if not st.session_state.api_key:
    # Validates if Groq API Key is missing.
        st.error("⚠️ Groq API key is missing. Please enter your API key in the left sidebar to proceed.")
        # Displays red error message alert directing user to provide API key in sidebar.

        st.stop()
        # Halts further execution until API key is supplied.

    st.session_state.messages.append({"role": "user", "content": prompt_to_process})
    # Appends user query to chat history in session state.

    with st.chat_message("user"):
    # Opens user chat bubble UI container.
        st.markdown(prompt_to_process)
        # Renders user query markdown text in the UI.

    with st.chat_message("assistant"):
    # Opens assistant chat bubble UI container.
        message_placeholder = st.empty()
        # Creates empty container placeholder for streaming LLM output.

        full_response = ""
        # Initializes empty string to accumulate streamed response chunks.

        try:
        # Encloses agent execution in try block for exception safety.

            agent = RecipeAgent(api_key=st.session_state.api_key, model_name=selected_model)
            # Instantiates RecipeAgent with current API key and selected Groq model.

            history_for_agent = st.session_state.messages[:-1]
            # Passes prior conversation history excluding current prompt to agent.

            response_stream = agent.generate_recipe(
            # Calls generate_recipe generator method on agent.
                dish_query=prompt_to_process,
                # Passes user query string.
                eaters=eaters_count,
                # Passes user-selected number of eaters.
                dietary_restrictions=dietary_options,
                # Passes user-selected dietary options.
                chat_history=history_for_agent
                # Passes chat history.
            )
            # Stores returned stream generator.

            for chunk in response_stream:
            # Iterates through streamed text chunks yielded by the agent.
                full_response += chunk
                # Appends new chunk to full response string.

                message_placeholder.markdown(full_response + "▌")
                # Renders cumulative response with a blinking cursor indicator.

            message_placeholder.markdown(full_response)
            # Re-renders final full response without cursor upon stream completion.

            st.session_state.messages.append({"role": "assistant", "content": full_response})
            # Appends full assistant response to session state chat history.

            st.download_button(
            # Renders a convenient download button to save recipe as a Markdown file.
                label="📥 Download Scaled Recipe (.md)",
                # Button label text.
                data=full_response,
                # Recipe markdown content payload.
                file_name=f"recipe_{prompt_to_process.replace(' ', '_')}_{eaters_count}eaters.md",
                # File name incorporating dish query and eater count.
                mime="text/markdown"
                # MIME type specified as text/markdown.
            )
            # Ends download button definition.

        except Exception as err:
        # Catches any error encountered during agent instantiation or LLM execution.
            st.error(f"❌ Error generating recipe: {str(err)}")
            # Displays error notification with detailed exception message.
