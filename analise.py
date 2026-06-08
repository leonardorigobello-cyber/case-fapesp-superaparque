import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. CONFIGURAÇÕES VISUAIS
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = [12, 6]
plt.rcParams['figure.dpi'] = 120

# 2. CARREGAR OS DADOS REAIS
filename = "Pesquisa Inovativa em Pequenas Empresas (PIPE).csv"
try:
    df = pd.read_csv(filename, sep=";")
    # Remove o caractere oculto BOM da primeira coluna de forma segura
    df.columns = df.columns.str.replace('\ufeff', '', regex=False).str.strip()
    print(f"✅ Arquivo '{filename}' carregado com sucesso!")
    print(f"Total de registros encontrados: {df.shape[0]}")
except Exception as e:
    print(f"❌ Erro ao ler o arquivo. Verifique o nome e local do arquivo CSV. Erro: {e}")
    exit()

import textwrap

import textwrap

# 3. ANÁLISE 1: Quantidade de empresas por área e sub-área do conhecimento (CORRIGIDO: SEM CORTES, SEM QUADRADINHOS)
print("\n📊 Processando e formatando Análise 1: Áreas e Sub-áreas juntas...")

# Agrupando pelas colunas reais do arquivo para gerar o arquivo CSV solicitado
area_subarea = df.groupby(['Área do Conhecimento', 'Subárea do Conhecimento']).size().reset_index(name='Quantidade')
area_subarea = area_subarea.sort_values(by='Quantidade', ascending=False)
area_subarea.to_csv('empresas_por_area_subarea.csv', index=False, sep=';', encoding='utf-8')

# Função corrigida: trocando o símbolo '➔' por um hífen '-' seguro para evitar o quadradinho
def formatar_label(row):
    area = str(row['Área do Conhecimento']).strip()
    subarea = str(row['Subárea do Conhecimento']).strip() if pd.notna(row['Subárea do Conhecimento']) else "Não Informado"
    # Junta usando 'Sub-área' com hífen e joga para a linha de baixo de forma limpa
    texto_completo = f"{area}\nSub-área: {subarea}"
    return "\n".join(textwrap.wrap(texto_completo, width=45))

# Criando as top 10 combinadas para o gráfico único
df_top10_comb = area_subarea.head(10).copy()
df_top10_comb['Label_Formatado'] = df_top10_comb.apply(formatar_label, axis=1)

# Redefinindo o tamanho da figura para dar espaço confortável ao texto lateral
fig, ax = plt.subplots(figsize=(13, 7))

# Criando o gráfico com paleta degradê corporativa
sns.barplot(
    data=df_top10_comb, 
    x='Quantidade', 
    y='Label_Formatado', 
    palette='Blues_r', 
    ax=ax
)

# Adicionando os valores exatos na ponta de cada barra (Data Labels)
for container in ax.containers:
    ax.bar_label(container, fmt='%d', padding=8, fontsize=10, weight='bold', color='#333333')

# Customização refinada do Layout (Visual Executivo)
ax.set_title('Top 10 Concessões PIPE por Área e Sub-área do Conhecimento', fontsize=14, weight='bold', pad=20, color='#111111')
ax.set_xlabel('Quantidade de Projetos / Empresas', fontsize=11, labelpad=10, weight='semibold')
ax.set_ylabel('Área do Conhecimento / Sub-área', fontsize=11, labelpad=15, weight='semibold')

# Removendo linhas de grade desnecessárias e bordas para limpar o visual
ax.xaxis.grid(False) 
ax.yaxis.grid(True, linestyle='--', alpha=0.5)
sns.despine(left=False, bottom=True)

# Ajustando as margens para o texto da esquerda respirar e não ser cortado
plt.subplots_adjust(left=0.35)
plt.tight_layout()

# Salvando a imagem final otimizada
plt.savefig('grafico_1_areas_e_subareas.png', bbox_inches='tight')
plt.close()

print("✅ Gráfico 1 ")

# 4. ANÁLISE 2: Quantidade de Empresas por Cidade (Município)
print("📊 Processando Análise 2: Distribuição por Cidades...")
cidades = df['Município'].value_counts().head(10).reset_index()
cidades.columns = ['Cidade', 'Quantidade']

plt.figure()
sns.barplot(data=cidades, x='Quantidade', y='Cidade', palette='Blues_r')
plt.title('Top 10 Cidades Paulistas com Maior Concentração de Projetos PIPE', fontsize=13, weight='bold', pad=15)
plt.xlabel('Número de Projetos')
plt.ylabel('Município')
plt.tight_layout()
plt.savefig('grafico_2_cidades.png')
plt.close()
print("✅ Gráfico 2 (Cidades) gerado com sucesso!")

# 5. ANÁLISE 3: Empresas de Ribeirão Preto e suas respetivas Áreas do Conhecimento
print("📊 Processando Análise 3: Foco em Ribeirão Preto...")
df_rp = df[df['Município'].str.lower().str.contains('ribeir', na=False)].copy()

# Salvando a listagem de empresas locais filtradas
empresas_rp = df_rp[['Empresa', 'Área do Conhecimento']].drop_duplicates().sort_values(by='Empresa')
empresas_rp.to_csv('empresas_pipe_ribeirao_preto.csv', index=False, sep=';', encoding='utf-8')

# Gráfico focado nas áreas do ecossistema de Ribeirão Preto
plt.figure()
rp_areas = df_rp['Área do Conhecimento'].value_counts().head(10)
sns.barplot(x=rp_areas.values, y=rp_areas.index, palette='magma')
plt.title('Perfil Tecnológico (Top Áreas) do PIPE em Ribeirão Preto', fontsize=13, weight='bold', pad=15)
plt.xlabel('Quantidade de Projetos Locais')
plt.ylabel('Área do Conhecimento')
plt.tight_layout()
plt.savefig('grafico_3_ribeirao_preto.png')
plt.close()
print("✅ Gráfico 3 (Ribeirão Preto) gerado com sucesso!")

# 6. ANÁLISE EXTRA: Linha do Tempo (Evolução Temporal)
print("📊 Processando Análise Extra (Evolução Temporal)...")
df['Data de Início'] = pd.to_datetime(df['Data de Início'], errors='coerce', dayfirst=True)
df['Ano_Inicio'] = df['Data de Início'].dt.year
df_temporal = df[(df['Ano_Inicio'] >= 2000) & (df['Ano_Inicio'] <= 2026)]
temporal_count = df_temporal['Ano_Inicio'].value_counts().sort_index().reset_index()
temporal_count.columns = ['Ano', 'Projetos']

plt.figure()
sns.lineplot(data=temporal_count, x='Ano', y='Projetos', marker='o', color='darkgreen', linewidth=2.5)
plt.title('Evolução Histórica de Concessões do Programa PIPE (2000 - 2026)', fontsize=13, weight='bold', pad=15)
plt.xlabel('Ano de Início')
plt.ylabel('Quantidade de Projetos Aprovados')
plt.tight_layout()
plt.savefig('grafico_4_evolucao_temporal.png')
plt.close()
print("✅ Gráfico 4 (Análise Extra Temporal) gerado com sucesso!")

print("\n🚀 Concluído! Todos os outputs estão calibrados e salvos localmente!")