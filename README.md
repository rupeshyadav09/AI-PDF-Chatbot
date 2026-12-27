# AI PDF Chatbot

Ask questions about text-based PDFs with Streamlit, Gemini and FAISS. Upload files, select Process PDFs, then ask a question. Chat history is displayed in the current session.

## Run
Install with `python -m pip install -r requirements.txt`. Set GEMINI_API_KEY in a local .env file or Streamlit deployment secrets. Run `python -m streamlit run app.py`.

## Privacy and limits
PDF text and questions go to Google Gemini. Avoid confidential files. Keyword filters can miss sensitive content or reject valid questions. Verify answers against the originals. Access to the hosted app consumes the owner's API quota. Keep access restricted during testing.
