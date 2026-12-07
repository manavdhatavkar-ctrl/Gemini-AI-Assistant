
# Gemini AI Assistant

An AI-powered conversational assistant built with Google's Gemini API, Python, and Streamlit. It supports persistent conversation memory, intelligent query routing, real-time information retrieval, and source attribution for web searches.

## Features

- **AI-powered conversations:** Answers general questions using Google Gemini.
- **Persistent conversation memory:** Saves conversation history to JSON and restores it after application restarts.
- **Intelligent query routing:** Routes queries to the appropriate data provider.
- **Live Bitcoin prices:** Retrieves current Bitcoin prices from CoinGecko.
- **Mumbai weather:** Retrieves current weather information from Open-Meteo.
- **Web search:** Uses Tavily to retrieve current information from the web.
- **Source attribution:** Displays clickable source links for web-search queries.
- **Provider attribution:** Identifies the external data provider used for real-time queries.
- **Streamlit chat interface:** Provides a browser-based conversational UI.
- **Terminal interface:** Also supports interaction through the command line.
- **Error handling:** Handles common external API connection failures gracefully.
- **Conversation management:** Allows users to clear conversation history.

## Tech Stack

- Python
- Google Gen AI SDK
- Gemini API
- Streamlit
- Tavily Search API
- CoinGecko API
- Open-Meteo API
- Requests
- python-dotenv
- JSON

## Architecture

```text
User
 |
 v
Streamlit UI / Terminal
 |
 v
GeminiAssistant
 |
 +--> QueryRouter
 |
 +--> ConversationMemory
 |
 +--> SearchService
 |
 +--> Gemini API
       |
       +--> General questions: Gemini
       +--> Bitcoin: CoinGecko
       +--> Mumbai weather: Open-Meteo
       +--> Current web information: Tavily
```

External information is retrieved when appropriate and provided to Gemini as context. Web-search source links are displayed separately in the interface.

## Project Structure

```text
gemini-ai-assistant/
|
+-- app/
|   +-- __init__.py
|   +-- assistant.py
|   +-- config.py
|   +-- gemini_client.py
|   +-- main.py
|   +-- memory.py
|   +-- router.py
|   +-- search.py
|
+-- data/
|   +-- conversation.json
|
+-- tests/
|   +-- test_assistant.py
|   +-- test_memory.py
|   +-- test_router.py
|   +-- test_search.py
|   +-- test_search_errors.py
|
+-- .env.example
+-- .gitignore
+-- requirements.txt
+-- streamlit_app.py
+-- README.md
```

The `tests/` directory is reserved for automated tests. The conversation JSON file is generated locally and is excluded from Git.

## Prerequisites

- Python 3.12 or newer, with a compatible package environment
- A Google Gemini API key
- A Tavily API key for web search
- Internet access

## Installation

### 1. Clone the repository

```bash
git clone <https://github.com/manavdhatavkar-ctrl/Gemini-AI-Assistant.git>
cd gemini-ai-assistant
```

Replace the placeholder with your repository URL after publishing.

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, consult the Python virtual-environment documentation or use Command Prompt activation instead.

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure API keys

Copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
```

Edit `.env` and add your own API keys:

```dotenv
GEMINI_API_KEY=your_gemini_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

Never commit `.env` or publish API keys.

## Running the Application

### Web interface

```bash
streamlit run streamlit_app.py
```

Open the local URL printed in the terminal, usually:

```text
http://localhost:8501
```

### Terminal interface

```bash
python -m app.main
```

Type `exit` to quit the terminal assistant.

## Example Queries

**General question**

```text
Explain neural networks in simple terms.
```

**Bitcoin price**

```text
What is the current Bitcoin price?
```

**Weather**

```text
What is the current weather in Mumbai?
```

**Web search**

```text
What is the latest AI news?
```

For web searches, the application can display source titles and clickable links beneath the response.

## Conversation Memory

Conversation history is stored locally in:

```text
data/conversation.json
```

The application creates the data directory when needed and loads saved history at startup. The history is excluded from version control because it may contain private conversation data.

Use the Clear Conversation option in the Streamlit sidebar to remove saved history.

## Error Handling

The application includes fallback responses for common network failures from CoinGecko, Open-Meteo, and Tavily. Gemini request errors are handled by the calling interface.

## Security

- Store API keys in `.env`.
- Keep `.env` out of version control.
- Commit `.env.example` with placeholder values only.
- Do not commit conversation history or personal data.
- Rotate an API key immediately if it is accidentally exposed.

## Testing

The project includes automated unit tests for query routing, conversation memory, search services, and error handling.

Run the complete test suite from the project root:

```powershell
python -m unittest discover -s tests -v
```

The tests cover:

- Query routing for Bitcoin, weather, web search, and general questions.
- Conversation memory, persistence, clearing, and message limits.
- Successful responses from CoinGecko, Open-Meteo, and Tavily.
- External API connection failures.
- Conversation rollback when a Gemini request fails.

**Latest test result:** 16 tests passed.

The search-service tests use mocked HTTP responses, so they do not require live calls to the external search APIs.

## Limitations

- The specialized weather route currently supports Mumbai.
- The Bitcoin route reports its configured currency, USD.
- Real-time information depends on the availability and limits of external APIs.
- Query routing uses predefined keywords and may misclassify some requests.
- Conversation memory is stored locally in a JSON file rather than a multi-user database.

## Future Improvements

- Expand automated unit and integration test coverage.
- Improve intent classification and query routing.
- Support additional cities, currencies, and data providers.
- Add conversation export and configurable memory management.
- Improve observability, logging, and deployment configuration.
- Deploy the application to a hosting platform.

## License

Choose a license before distributing the project. For example, the MIT License permits broad reuse with attribution; add a `LICENSE` file if you choose it.
