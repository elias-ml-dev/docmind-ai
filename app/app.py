import streamlit as st
import base64
from pathlib import Path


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

    st.button(
        "Processar documento",
        type="primary",
        use_container_width=True,
        disabled=True
    )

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
        st.write("Nenhum documento carregado")

        st.divider()

        st.caption("Status")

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
            st.metric("Chunks", "—")

        with dimension_col:
            st.metric("Dimensão", "—")

    with st.expander("Configurações do RAG"):
        st.write("Aguardando integração.")

    with st.expander("Contexto recuperado"):
        st.write("Nenhuma consulta realizada.")