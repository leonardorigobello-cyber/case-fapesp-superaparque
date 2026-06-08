import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import textwrap

# 1. CONFIGURAÇÕES VISUAIS DOS GRÁFICOS
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = [12, 6]
plt.rcParams['figure.dpi'] = 120

filename_limpo = "dados_pipe_limpos.csv"

try:
    # Ler a base de dados tratada que você me mostrou
    df = pd.read_csv(filename_limpo, sep=";", encoding='utf-8')
    print(f"✅ Dados limpos carregados com sucesso! Total de registros para análise: {df.shape[0]}")
except Exception as e:
    print(f"❌ Erro ao ler os dados limpos. Garanta que o arquivo '{filename_limpo}' está na mesma pasta. Erro: {e}")
    exit()

# ==============================================================================
# ANÁLISE 1: Quantidade de empresas por área e sub-área do conhecimento
# ==============================================================================
print("\n📊 Gerando Análise 1 (Área e Sub-área juntas)...")

area_subarea = df.groupby(['Área do Conhecimento', 'Subárea do Conhecimento']).size().reset_index(name='Quantidade')
area_subarea = area_subarea.sort_values(by='Quantidade', ascending=False)
# Salva o arquivo de apoio solicitado no item 1
area_subarea.to_csv('empresas_por_area_subarea.csv', index=False, sep=';', encoding='utf-8')

# Função com quebra de linha inteligente para o gráfico e uso de 'Sub-área' com hífen
def formatar_label(row):
    area = str(row['Área do Conhecimento']).strip()
    subarea = str(row['Subárea do Conhecimento']).strip()
    texto_completo = f"{area}\nSub-área: {subarea}"
    return "\n".join(textwrap.wrap(texto_completo, width=45))

df_top10_comb = area_subarea.head(10).copy()
df_top10_comb['Label_Formatado'] = df_top10_comb.apply(formatar_label, axis=1)

fig, ax = plt.subplots(figsize=(13, 7))
sns.barplot(data=df_top10_comb, x='Quantidade', y='Label_Formatado', palette='Blues_r', ax=ax)

# Rótulos de dados (Data Labels) para eliminar o "adivinhar" do eixo X
for container in ax.containers:
    ax.bar_label(container, fmt='%d', padding=8, fontsize=10, weight='bold', color='#333333')

ax.set_title('Top 10 Concessões PIPE por Área e Sub-área do Conhecimento', fontsize=14, weight='bold', pad=20)
ax.set_xlabel('Quantidade de Projetos / Empresas', fontsize=11, weight='semibold')
ax.set_ylabel('Área do Conhecimento / Sub-área', fontsize=11, weight='semibold')
ax.xaxis.grid(False) 
ax.yaxis.grid(True, linestyle='--', alpha=0.5)
sns.despine(left=False, bottom=True)
plt.subplots_adjust(left=0.35)
plt.tight_layout()
plt.savefig('grafico_1_areas_e_subareas.png', bbox_inches='tight')
plt.close()

# ==============================================================================
# ANÁLISE 2: Quantidade de Empresas por Cidade (Município)
# ==============================================================================
print("📊 Gerando Análise 2 (Distribuição por Cidades)...")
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

# ==============================================================================
# ANÁLISE 3: Empresas de Ribeirão Preto e respectivas Áreas do Conhecimento
# ==============================================================================
print("📊 Gerando Análise 3 (Foco em Ribeirão Preto)...")
df_rp = df[df['Município'].str.lower().str.contains('ribeir', na=False)].copy()

# Salvando a listagem exigida de empresas e áreas locais
empresas_rp = df_rp[['Empresa', 'Área do Conhecimento']].drop_duplicates().sort_values(by='Empresa')
empresas_rp.to_csv('empresas_pipe_ribeirao_preto.csv', index=False, sep=';', encoding='utf-8')

plt.figure()
rp_areas = df_rp['Área do Conhecimento'].value_counts().head(10)
sns.barplot(x=rp_areas.values, y=rp_areas.index, palette='magma')
plt.title('Perfil Tecnológico (Top Áreas) do PIPE em Ribeirão Preto', fontsize=13, weight='bold', pad=15)
plt.xlabel('Quantidade de Projetos Locais')
plt.ylabel('Área do Conhecimento')
plt.tight_layout()
plt.savefig('grafico_3_ribeirao_preto.png')
plt.close()

# ==============================================================================
# ANÁLISE EXTRA: Linha do Tempo (Evolução Temporal)
# ==============================================================================
print("📊 Gerando Análise Extra (Evolução Temporal)...")
df['Data de Início'] = pd.to_datetime(df['Data de Início'], errors='coerce', dayfirst=True)
df['Ano_Inicio'] = df['Data de Início'].dt.year

# Ajuste automático considerando dados históricos de 2000 até o ano atual de 2026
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

print("\n🚀 Sucesso! Todos os gráficos foram gerados perfeitamente com base nos dados limpos!")