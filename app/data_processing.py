import pandas as pd
import os

def load_data():
    # Caminho da pasta onde estão as planilhas de produtos
    data_folder = 'data'
    
    # Listar todos os arquivos .xlsx no diretório
    arquivos = [f for f in os.listdir(data_folder) if f.endswith('.xlsx')]
    
    all_data = []
    
    for arquivo in arquivos:
        try:
            # Caminho completo do arquivo
            file_path = os.path.join(data_folder, arquivo)
            
            # Tentar carregar o arquivo com openpyxl
            df = pd.read_excel(file_path, engine='openpyxl', header=0)  # Usando a primeira linha como cabeçalho

            # Limpar os nomes das colunas (remover espaços e tabulações)
            df.columns = df.columns.str.strip()  # Remove espaços extras
            df.columns = df.columns.str.replace('\t', '')  # Remove tabulações, se houver

            # Verificar se a coluna 'Preço' existe
            if 'Preço' in df.columns:
                # Remover espaços extras e substituir vírgulas por pontos
                df['Preço'] = df['Preço'].astype(str)  # Garantir que os valores sejam tratados como strings
                df['Preço'] = df['Preço'].str.replace(',', '.')  # Substitui vírgulas por pontos
                df['Preço'] = pd.to_numeric(df['Preço'], errors='coerce')  # Converte para numérico, invalidos tornam-se NaN
            else:
                print(f"A coluna 'Preço' não foi encontrada no arquivo {arquivo}!")

            # Remover colunas completamente vazias
            df = df.dropna(axis=1, how='all')
            
            # Verificar se o DataFrame não está vazio após limpeza
            if df.empty:
                print(f"O arquivo {arquivo} está vazio após o pré-processamento.")
            else:
                all_data.append(df)
        
        except Exception as e:
            print(f"Erro ao ler o arquivo {arquivo}: {e}")
    
    # Concatenar todos os DataFrames em um único DataFrame
    if all_data:
        unified_data = pd.concat(all_data, ignore_index=True)
    else:
        unified_data = pd.DataFrame()  # Criar um DataFrame vazio se não houver dados

    return unified_data


def preprocess_data(data):
    # Garantir que a coluna 'Preço' seja numérica, caso não tenha sido feito antes
    if 'Preço' in data.columns:
        data['Preço'] = pd.to_numeric(data['Preço'], errors='coerce')  # Coerce converte os erros para NaN
    else:
        print("A coluna 'Preço' não foi encontrada!")
    
    # Remover linhas com valores nulos em 'Preço'
    data = data.dropna(subset=['Preço'])

    # Remover duplicatas baseadas em 'ID' ou qualquer outra coluna relevante
    data = data.drop_duplicates(subset=['ID'])

    return data
