import os
from dotenv import load_dotenv
load_dotenv()  # Carrega as variáveis de ambiente do arquivo .env

class Config:
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
