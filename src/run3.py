import pandas as pd
from sqlalchemy import create_engine
from sheets.generate_data import generate_process
from model.model import model_data
import os

# Exemplo de conexão (ajuste para seu usuário, senha, host, porta e banco)
engine = create_engine('postgresql://andre:pass@localhost:15432/yakult')

# Supondo que você já tem o DataFrame df
df = generate_process(sheet_name="Controle de vendas - Yakult", tab_name="controle vendas cliente")

print(df.head())
print(df.columns)

df = model_data(df[["nome", "end", "produto", "qtde", "valor", "data_pgto", "avista", "pago"]])

# depois de preencher/normalizar seu df
# adiciona coluna com timestamp UTC do momento da inserção
df['process_time'] = pd.Timestamp.now(tz='UTC')

df = df.rename(columns={
    "nome": "cliente",
    "end": "endereco",
    "qtde": "quantidade",
    "data_pgto": "data_pagamento",
    "avista": "opcao_pagamento_avista",
    "pago": "opcao_pagamento_aprazo"
})

# Insere no banco (substitua 'yakult_vendas' pelo nome da sua tabela)
df.to_sql('yakult_vendas_tmp', con=engine, schema="yakult", if_exists='append', index=False)