from pathlib import Path

# Caminhos
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
DB_PATH = DATA_DIR / "vector_db"

# Modelos
EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
GEMINI_MODEL = "gemini-3.5-flash-lite"

# Chunking
CHUNK_SIZE = 300
CHUNK_OVERLAP = 60

# Banco vetorial
COLLECTION_NAME = "documents_300"

# Retrieval
TOP_K = 3