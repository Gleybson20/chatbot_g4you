from app.data_processing import load_data, preprocess_data

# Carregar e processar os dados
data = load_data()
data = preprocess_data(data)

# Verificar as primeiras linhas dos dados após a unificação e pré-processamento
print(data.head())
