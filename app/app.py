
import streamlit as st
import base64
import chromadb
import tempfile

from pathlib import Path
from uuid import uuid4

from src.embeddings import load_model
from src.generation import create_gemini_client
from src.rag import index_document
from src.vector_store import get_collection


# Caminhos
APP_DIR = Path(__file__).parent
logo_path = APP_DIR / "assets" / "logo.svg"


# Configurações da página
st.set_page_config(
    page_title="DocMind AI",
    page_icon=str(logo_path),
    layout="wide",
    initial_sidebar_state="expanded"
)


def load_css():
    css_path = APP_DIR / "styles.css"
    waves_path = APP_DIR / "assets" / "waves.svg"

    waves_base64 = base64.b64encode(
        waves_path.read_bytes()
    ).decode("utf-8")

    css = css_path.read_text(encoding="utf-8")

    css = css.replace(
        "__WAVES__",
        f"data:image/svg+xml;base64,{waves_base64}"
    )

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )


load_css()


# Gerenciamento de estado da sessão
if "messages" not in st.session_state:
    st.session_state.messages = []

if "document_name" not in st.session_state:
    st.session_state.document_name = None

if "document_processed" not in st.session_state:
    st.session_state.document_processed = False

if "total_chunks" not in st.session_state:
    st.session_state.total_chunks = 0

if "embedding_dimension" not in st.session_state:
    st.session_state.embedding_dimension = None

if "collection" not in st.session_state:
    st.session_state.collection = None

if "retrieved_context" not in st.session_state:
    st.session_state.retrieved_context = []


# Inicialização dos recursos
@st.cache_resource
def get_embedding_model():
    return load_model()


def initialize_resources():

    if "model" not in st.session_state:
        st.session_state.model = get_embedding_model()

    if "db_client" not in st.session_state:
        st.session_state.db_client = chromadb.EphemeralClient()

    if "gemini_client" not in st.session_state:
        st.session_state.gemini_client = create_gemini_client()


# Processamento do documento
def process_uploaded_document(uploaded_file):

    initialize_resources()

    collection_name = f"document_{uuid4().hex}"

    collection = get_collection(
        st.session_state.db_client,
        name=collection_name
    )

    with tempfile.TemporaryDirectory() as temp_dir:

        file_path = Path(temp_dir) / Path(uploaded_file.name).name

        file_path.write_bytes(uploaded_file.getvalue())

        total_chunks = index_document(
            file_path,
            st.session_state.model,
            collection
        )

    if total_chunks == 0:
        st.session_state.db_client.delete_collection(
            name=collection_name
        )

        raise ValueError("Nenhum conteúdo textual encontrado.")

    if st.session_state.collection is not None:
        st.session_state.db_client.delete_collection(
            name=st.session_state.collection.name
        )

    st.session_state.collection = collection
    st.session_state.document_name = uploaded_file.name
    st.session_state.total_chunks = total_chunks

    st.session_state.embedding_dimension = (
        st.session_state.model.get_sentence_embedding_dimension()
    )

    st.session_state.document_processed = True
    st.session_state.messages = []
    st.session_state.retrieved_context = []


# Barra lateral
with st.sidebar:

    logo_col, title_col = st.columns([1, 3])

    with logo_col:
        st.image(str(logo_path), width=58)

    with title_col:
        st.markdown(
            '<div class="brand-name">DocMind <span>AI</span></div>',
            unsafe_allow_html=True
        )

    st.caption("Inteligência aplicada a documentos")

    st.divider()

    st.markdown("### Documentos")

    uploaded_file = st.file_uploader(
        "Carregar documento PDF",
        type=["pdf"]
    )

    # Botão de processamento
    if st.button(
        "Processar documento",
        type="primary",
        use_container_width=True,
        disabled=uploaded_file is None
    ):

        with st.spinner("Processando documento..."):

            process_uploaded_document(uploaded_file)
            
        st.success("Documento processado com sucesso!")

    st.divider()

    st.button(
        "Limpar conversa",
        use_container_width=True,
        disabled=True
    )

    st.caption("DocMind AI | v1.0.0")


# Área principal
chat_column, technical_column = st.columns(
    [3, 1.3],
    gap="large"
)


# Chat
with chat_column:

    st.header("Chat com documentos")

    st.caption(
        "Seu assistente inteligente para análise de documentos."
    )

    st.divider()

    with st.container(height=470, border=False):

        with st.chat_message(
            "assistant",
            avatar=str(logo_path)
        ):

            if st.session_state.document_processed:

                st.markdown(
                    "**Documento processado!**"
                )

                st.write(
                    f"O documento {st.session_state.document_name} "
                    "foi indexado com sucesso."
                )

                st.write(
                    "Estou pronto para responder perguntas "
                    "sobre seu conteúdo."
                )

            else:

                st.markdown(
                    """
                    **Olá! Sou o DocMind AI.**

                    Carregue um documento PDF para começarmos.

                    Posso ajudar você a encontrar informações,
                    esclarecer dúvidas e compreender o conteúdo
                    do seu documento.
                    """
                )

    st.chat_input(
        "Faça uma pergunta sobre o documento...",
        disabled=True
    )

    st.markdown(
        '<div class="chat-footer">'
        'Respostas baseadas no conteúdo do documento.'
        '</div>',
        unsafe_allow_html=True
    )


# Painel técnico
with technical_column:

    st.subheader("Painel técnico")

    with st.container(border=True):

        st.caption("Documento atual")

        st.write(
            st.session_state.document_name
            or "Nenhum documento carregado"
        )

        st.divider()

        st.caption("Status")

        if st.session_state.document_processed:

            st.markdown(
                '<div class="status-waiting">'
                '<span class="status-dot"></span>'
                'Documento indexado'
                '</div>',
                unsafe_allow_html=True
            )

        else:

            st.markdown(
                '<div class="status-waiting">'
                '<span class="status-dot"></span>'
                'Aguardando documento'
                '</div>',
                unsafe_allow_html=True
            )

        st.divider()

        chunks_col, dimension_col = st.columns(2)

        with chunks_col:

            st.metric(
                "Chunks",
                st.session_state.total_chunks
                if st.session_state.document_processed
                else "—"
            )

        with dimension_col:

            st.metric(
                "Dimensão",
                st.session_state.embedding_dimension
                if st.session_state.document_processed
                else "—"
            )

    with st.expander("Configurações do RAG"):
        st.write("Aguardando integração.")

    with st.expander("Contexto recuperado"):
        st.write("Nenhuma consulta realizada.")
