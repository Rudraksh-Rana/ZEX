import streamlit as st
from rag_pipeline import RagPipeline

st.set_page_config(page_title="ZEX AI", page_icon="🤖", layout="centered")


def initialize_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "rag" not in st.session_state:
        st.session_state.rag = RagPipeline()
    if "pdf_processed" not in st.session_state:
        st.session_state.pdf_processed = False


def handle_pdf_upload(uploaded_file):
    try:
        message = st.session_state.rag.process_pdf(uploaded_file)
        st.session_state.pdf_processed = True
        st.session_state.messages = []
        st.success(message)
    except ValueError as e:
        st.error(str(e))
    except Exception as e:
        st.error(f"Error processing PDF: {str(e)}")


def handle_clear_chat():
    st.session_state.messages = []


def handle_user_input(prompt):
    if not st.session_state.pdf_processed:
        st.warning("Please upload a PDF first.")
        return

    st.session_state.messages.append({"role": "user", "content": prompt})

    try:
        with st.spinner("Thinking..."):
            result = st.session_state.rag.ask(prompt)
            answer = result["answer"]
            sources = result["sources"]

        st.session_state.messages.append(
            {"role": "assistant", "content": answer, "sources": sources}
        )
    except RuntimeError as e:
        st.error(str(e))
    except Exception as e:
        st.error(f"Error generating response: {str(e)}")


def main():
    initialize_session_state()

    with st.sidebar:
        st.header("📄 Upload Document")
        uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

        if uploaded_file is not None:
            handle_pdf_upload(uploaded_file)

        st.divider()

        if st.session_state.pdf_processed:
            st.success("✅ Ready to answer questions")
        else:
            st.info("⚠️ Please upload a PDF first")

        if st.button("🗑️ Clear Chat", on_click=handle_clear_chat):
            pass

    st.title("🤖 ZEX AI")
    st.caption("Upload a PDF in the sidebar, then ask anything about it.")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

            if message["role"] == "assistant" and "sources" in message:
                sources = message["sources"]
                if sources:
                    with st.expander("📚 Source chunks"):
                        for i, source in enumerate(sources, 1):
                            st.text(f"Source {i}:\n{source}\n")

    if prompt := st.chat_input("Ask something about your document..."):
        handle_user_input(prompt)


if __name__ == "__main__":
    main()
