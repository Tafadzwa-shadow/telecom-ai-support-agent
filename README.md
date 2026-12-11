# TelecomAI | Intelligent Customer Support Agent

Independent learning prototype, not affiliated with a telecom operator. Synthetic knowledge base, no live account or ticket system. Built with Python and Streamlit. Optional OpenAI Responses API generation with local lexical retrieval (RAG), not embeddings or a vector database. Free demo mode retrieves an article without a language model.

## Run locally
Python 3.11 or 3.12 recommended. From this folder:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Windows: use `py -m venv .venv` and `.venv\Scripts\activate` instead of the first two commands in Command Prompt.

Open the displayed local URL. Demo mode needs no API key. To try RAG, select LLM + retrieval and enter your own OpenAI API key and a model your project can access. Never commit a key. API billing is separate from ChatGPT. Use synthetic questions only.

## Architecture
User → Streamlit → escalation rules / keyword retrieval → knowledge.json → optional OpenAI model → answer + retrieved article IDs. History is displayed; previous question is used for follow-up escalation, not full LLM conversational memory.

## Tests
`python -m unittest -v` runs six local routing checks. These do not evaluate the live LLM. Manually test the LLM for accuracy, fabricated offers, source alignment and unsupported requests before sharing results.

## Deployment
Create a GitHub repository and upload the project files including the hidden `.streamlit/config.toml` and `.gitignore`. Do not upload `.venv` or any API credentials. On https://share.streamlit.io select the repository, branch and `app.py`. Public viewers can use free mode without spending your API credits. LLM mode uses the visitor's own key; use it locally for your own recorded demo.

## Limitations and next steps
Small English-only synthetic knowledge base; lexical retrieval may miss paraphrases. No live tickets, billing, USSD codes or network status. No production privacy/authentication or robust prompt-injection testing. Add embeddings, vector database, measured retrieval and generation evaluation, authenticated CRM integration and monitoring in future versions.
