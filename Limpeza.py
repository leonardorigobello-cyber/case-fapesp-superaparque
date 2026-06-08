import pandas as pd

print("⏳ [ETL] A iniciar o processo de limpeza e higienização dos dados...")

filename_original = "Pesquisa Inovativa em Pequenas Empresas (PIPE).csv"
filename_limpo = "dados_pipe_limpos.csv"

try:
    # 1. Carregar os dados originais
    df_raw = pd.read_csv(filename_original, sep=";", encoding='utf-8')
    
    # 2. Remover o caractere oculto BOM e espaços extras dos nomes das colunas
    df_raw.columns = df_raw.columns.str.replace('\ufeff', '', regex=False).str.strip()
    
    # 3. Filtrar apenas linhas com número de processo FAPESP válido (remove o rodapé com metadados)
    df = df_raw[df_raw['N. Processo'].str.contains(r'\d{2}/\d{5}-\d', na=False, regex=True)].copy()
    
    # 4. Remover colunas fantasma ou totalmente vazias
    df = df.dropna(how='all', axis=1)
    if 'Unnamed: 33' in df.columns:
        df = df.drop(columns=['Unnamed: 33'])
        
    # 5. Tratar valores nulos em colunas estratégicas para evitar erros na análise
    df['Área do Conhecimento'] = df['Área do Conhecimento'].fillna("Não Informado")
    df['Subárea do Conhecimento'] = df['Subárea do Conhecimento'].fillna("Não Informado")
    df['Município'] = df['Município'].fillna("Não Informado")
    df['Empresa'] = df['Empresa'].fillna("Não Informado")

    # 6. Guardar o novo ficheiro CSV limpo
    df.to_csv(filename_limpo, index=False, sep=';', encoding='utf-8')
    
    print("\n✨ Processo concluído com sucesso!")
    print(f"📁 Ficheiro limpo guardado como: '{filename_limpo}'")
    print(f"📊 Linhas originais: {df_raw.shape[0]} | Linhas válidas pós-limpeza: {df.shape[0]}")

except Exception as e:
    print(f"❌ Erro crítico no processo de limpeza: {e}")