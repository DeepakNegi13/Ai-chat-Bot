# ChatBot

Set up and run this chatbot on your computer by cloning the GitHub repository.

## Requirements

- Git
- Python 3
- A Gemini API key and a Gemini model name

## 1. Clone the repository

Replace `OWNER/REPOSITORY` with the owner and repository name from GitHub:

```bash
git clone https://github.com/OWNER/REPOSITORY.git
cd REPOSITORY/chatBot
```

If this chatbot folder is the repository root on GitHub, just run `cd REPOSITORY`.

## 2. Create and activate a virtual environment

On Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install dependencies

With the virtual environment activated, run:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Configure Gemini

Make a local copy of the example environment file.

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

On macOS or Linux:

```bash
cp .env.example .env
```

Open `.env` and set `GEMINI_API_KEY` to your Gemini API key and `GEMINI_MODEL` to a model name available to your account. You can also edit `SYSTEM_PROMPT`. Keep your API key private; `.env` is excluded by `.gitignore`.

## 5. Run the chatbot

From the `chatBot` folder, with the virtual environment activated, run:

```bash
python main.py
```
```bash
- for exit to the conversation : type "/bye" to the input
```


Enter a question when prompted. The chatbot prints its response in the terminal.
