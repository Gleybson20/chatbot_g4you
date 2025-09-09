import openai
from config import Config

# Configuração da chave da API OpenAI
openai.api_key = Config.OPENAI_API_KEY

def generate_response(user_input, data):
    # Gera o prompt baseado na entrada do usuário e dados carregados
    prompt = f"Você é um assistente virtual de uma loja online que deve fazer dietas personalizadas baseadas nos produtos da base de dados. O usuário perguntou: {user_input}. Responda com base nos seguintes dados de produtos: {data.head(5)}"
    
    # Chamada para o modelo da OpenAI (GPT-3 ou similar)
    response = openai.Completion.create(
        engine="text-davinci-003",  # Ou outro modelo de sua escolha
        prompt=prompt,
        max_tokens=150,
        n=1,
        stop=None,
        temperature=0.7,
    )

    return response.choices[0].text.strip()
