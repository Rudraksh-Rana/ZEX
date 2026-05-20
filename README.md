# 🤖 ZEX AI

A production-ready RAG (Retrieval-Augmented Generation) chatbot that answers questions exclusively from uploaded PDF documents. **100% FREE — Runs entirely locally with no API costs!**

[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35.0-red.svg)](https://streamlit.io)
[![LangChain](https://img.shields.io/badge/LangChain-0.2.1-green.svg)](https://www.langchain.com)
[![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-blueviolet.svg)](https://ollama.ai)
[![FAISS](https://img.shields.io/badge/FAISS-1.13.0-yellow.svg)](https://github.com/facebookresearch/faiss)

## Features

- 📄 Upload PDF documents and extract text automatically
- 🧠 Intelligent RAG pipeline for document understanding
- 🔍 Semantic search through document content
- 💬 Chat interface with conversation history
- 📚 View source chunks for every answer
- 🚫 Never answers from training knowledge—only from documents
- 💰 **Completely free** — runs locally on your computer
- ⚡ Built with LangChain, FAISS, and Ollama

## Tech Stack

- **Backend**: Python 3.10+, LangChain, Ollama (local LLM)
- **Vector Store**: FAISS (faiss-cpu)
- **Document Processing**: PyPDF
- **Frontend**: Streamlit
- **Embeddings**: Ollama local embeddings (free)
- **LLM**: Mistral (free, runs locally)

## Setup Instructions (5 minutes)

### Prerequisites
- Python 3.10 or higher
- Ollama (free, local AI runtime)

### Installation

1. **Download Ollama**:
   - Go to https://ollama.ai
   - Download for Windows/Mac/Linux
   - Install it

2. **Clone or navigate to the project**:
   ```bash
   cd d:\ZEX
   ```

3. **Install Python dependencies** (one-time):
   ```bash
   pip install -r requirements.txt
   ```

4. **Start Ollama** (keep this running):
   Open a new Command Prompt/Terminal and run:
   ```bash
   ollama pull mistral
   ollama serve
   ```
   
   This downloads the Mistral model (~4GB, one-time download) and starts the local AI server.

5. **Run the application** (in a different terminal):
   ```bash
   cd d:\ZEX
   streamlit run app.py
   ```

   The app will open at `http://localhost:8501`

## Usage

1. **Ollama Running**: Make sure `ollama serve` is running in another terminal
2. **Upload a PDF**: Click the file uploader in the sidebar
3. **Ask Questions**: Type your question in the chat box
4. **View Sources**: Expand "📚 Source chunks" to see document references
5. **Clear Chat**: Use the "🗑️ Clear Chat" button to start fresh

## How It Works

1. **Document Processing**: PDFs are parsed into text
2. **Chunking**: Text split into overlapping pieces (1000 chars, 200 overlap)
3. **Embedding**: Chunks embedded locally using Ollama (no cloud calls)
4. **Vector Store**: Embeddings stored in FAISS for fast retrieval
5. **Retrieval**: Questions embedded and matched to relevant chunks
6. **Generation**: Mistral LLM generates answers using only retrieved context

## Project Structure

```
zex-ai/
├── app.py                  # Main Streamlit application
├── rag_pipeline.py         # RAG logic with Ollama integration
├── config.py               # Configuration constants
├── requirements.txt        # Python dependencies
├── .env.example            # (Optional) environment template
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## FAQ

### Q: Do I need an OpenAI API key?
**A**: No! Everything runs locally on your computer for free.

### Q: What about privacy?
**A**: Your PDFs never leave your computer. Everything stays local.

### Q: How much storage does this need?
**A**: ~4GB for the Mistral model + space for FAISS indexes.

### Q: Can I use a different model?
**A**: Yes! Run `ollama pull llama2` or `ollama pull neural-chat` instead.

### Q: How fast is it?
**A**: Depends on your CPU. First response takes 10-30 seconds, then faster as model loads into memory.

## Common Errors and Fixes

| Error | Fix |
|-------|-----|
| `Connection refused` or `Could not connect to Ollama` | Make sure `ollama serve` is running in another terminal |
| `Model not found: mistral` | Run `ollama pull mistral` |
| `Slow performance` | This is normal on first use. Mistral is CPU-only; add `--gpu` flag if you have NVIDIA GPU |
| `Out of memory` | Try a smaller model: `ollama pull orca-mini` (~2GB) |

## GPU Acceleration (Optional)

If you have an NVIDIA GPU, Ollama can use it for faster responses:
```bash
ollama pull mistral
ollama serve --gpu
```

## Notes

- The chatbot uses Mistral with temperature=0 for factual, deterministic answers
- Maximum 4 document chunks retrieved per question
- FAISS index rebuilt fresh with each new PDF upload
- All processing happens on your machine; nothing sent to cloud

## Demo

[Demo GIF coming soon]

## License

MIT License

## Support

For issues or questions, please open an issue on GitHub.

---

**That's it! No API keys, no subscriptions, no cloud costs. Just pure local AI. Enjoy! 🚀**
