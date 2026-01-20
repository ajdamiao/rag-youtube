import os
from dotenv import load_dotenv
from openai import OpenAI
from PyPDF2 import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

load_dotenv()
client = OpenAI()
qdrant_client = QdrantClient()


def extract_text_from_pdf(file_path):
    with open(file_path, 'rb') as file:
        pdf = PdfReader(file)
        
        text = ' '.join(page.extract_text() for page in pdf.pages)
    return text
    
def create_chunck(text):
    custom_text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        length_function=len
    )
    
    chunks = custom_text_splitter.create_documents([text])
    
    return chunks

def embed(text):
    response = client.embeddings.create(
        input=text,
        model='text-embedding-3-small'
    )
    
    print(response.data[0].embedding[:15])
    
    return response.data[0].embedding

def create_collection():
    qdrant_client.create_collection(
        collection_name='regras',
        vectors_config=VectorParams(size=1536, distance=Distance.DOT)
    )
    
def insert_embed(id, text, embed):
    qdrant_client.upsert(
        collection_name='regras',
        points=[PointStruct(
            id=id,
            vector=embed,
            payload={'text': text}
        )
        ]
    )
    
def similarity_search(query):
    
    query_embedded = embed(query)
    
    results = qdrant_client.query_points(
        collection_name='regras',
        query=query_embedded,
        limit=5,
        with_payload=True
    )


    sorted_points = sorted(
        results.points,
        key=lambda x: x.score,
        reverse=True
    )
    
    for item in sorted_points:
        print(item.payload['text'])
        print(' ')
        print(' --- FIM TEXTO --- ')


if __name__ == "__main__":
    
    similarity_search('como sair da cadeia')