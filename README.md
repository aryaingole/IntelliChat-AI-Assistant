# IntelliChat – AI Chat Assistant

A simple, polished AI chat application built with **Python**, the **OpenAI API**, and **Streamlit**. This project demonstrates LLM API integration, conversation management, custom system instructions, parameter controls, token usage tracking, and basic error handling.

## Features

- Chat interface for user prompts and AI responses
- Conversation history maintained during the session
- Custom assistant instructions (system message)
- Model selection, creativity/temperature, and response-token controls
- Prompt and completion token usage counters
- Basic API error handling and secure API-key configuration
- Responsive Streamlit interface

## Tech stack

- Python
- OpenAI Python SDK
- Streamlit
- python-dotenv

## Run locally

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Create and activate a virtual environment.
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Copy `.env.example` to `.env` and add your own API key:

   ```env
   OPENAI_API_KEY=your_api_key_here
   ```

6. Start the app:

   ```bash
   streamlit run app.py
   ```

7. Open the local URL shown in your terminal.

## Deploy on Streamlit Community Cloud

1. Push this project to a GitHub repository.
2. Sign in to Streamlit Community Cloud and create a new app.
3. Select your repository and set the main file path to `app.py`.
4. In **App settings → Secrets**, add:

   ```toml
   OPENAI_API_KEY = "your_api_key_here"
   ```

5. Deploy the app and test it using a few prompts.

Never commit `.env`, API keys, or `secrets.toml` to GitHub.

## Suggested testing checklist

- [ ] A normal question returns an AI response.
- [ ] Follow-up questions use earlier conversation context.
- [ ] Custom instructions change the assistant's response style.
- [ ] New conversation clears the chat history.
- [ ] Usage counters increase after successful API requests.
- [ ] Missing or invalid API keys show a helpful error.
- [ ] The deployed website works on desktop and mobile.

## Project learning outcomes

This project practices:
1. LLM API authentication and environment-variable management.
2. System and user messages and conversation history.
3. Model parameters and response-token limits.
4. Structured API usage metadata.
5. Basic exception handling and user-facing feedback.
6. Building and deploying a basic AI web application.

## Limitations and next improvements

- Chat history is stored in Streamlit session state and is not permanently saved.
- Token counts are shown; monetary cost is not calculated because pricing depends on the selected model and current provider rates.
- Add persistent chat storage, authentication, streaming responses, file upload, and automated tests as future improvements.

## Author

**Arya Ingole**  
Computer Engineering Graduate | Generative AI & Python Projects

Add your GitHub and LinkedIn profile links here.
