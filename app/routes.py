from flask import Flask, render_template, request, jsonify
from chatbot import generate_response
from data_processing import load_data, preprocess_data
import os

# Definindo os caminhos absolutos para os arquivos
template_path = r'C:\Users\pcada\OneDrive\Desktop\chatbot_g4you\templates'
static_path = r'C:\Users\pcada\OneDrive\Desktop\chatbot_g4you\static'

app = Flask(__name__, static_folder=static_path, template_folder=template_path)

# Carregar e processar os dados dos produtos
data = load_data()
data = preprocess_data(data)

@app.route('/')
def home():
    # Renderiza o template index.html
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    # Recebe a pergunta do usuário do frontend
    user_input = request.form['question']
    print(f"Pergunta recebida: {user_input}")  # Verifique se a pergunta foi recebida
    
    # Gerar uma resposta com base na pergunta utilizando o chatbot
    response = generate_response(user_input, data)
    print(f"Resposta gerada: {response}")  # Verifique se a resposta está sendo gerada

    return jsonify({'response': response})

if __name__ == "__main__":
    app.run(debug=True)
