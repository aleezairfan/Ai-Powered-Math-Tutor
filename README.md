# AI Math Tutor

A web app that tutors math using hints and guiding questions instead of just giving answers.

## How it works
- Built with Python and Streamlit
- Uses the Anthropic API (Claude) to generate responses
- A custom system prompt makes the AI teach step by step like a Socratic tutor
- Chat history is kept in Streamlit session state so the tutor remembers the conversation

## Run it yourself
1. Clone this repo
2. `pip install -r requirements.txt`
3. Add your API key to `.streamlit/secrets.toml` as `ANTHROPIC_API_KEY = "your-key"`
4. `streamlit run app.py`

## Live demo
(add your link here after publishing)
