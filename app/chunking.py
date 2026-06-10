from langchain_text_splitters import RecursiveCharacterTextSplitter,CharacterTextSplitter
def recursive_chunking(text):
    splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
    return splitter.split_text(text)

def sentence_chunking(text):
    splitter=CharacterTextSplitter.from_tiktoken_encoder(
        separator=".",chunk_size=500,chunk_overlap=50
    )
    return splitter.split_text(text)