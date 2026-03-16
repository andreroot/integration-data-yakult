import psycopg2
from psycopg2.extras import execute_batch
import uuid
import random
from datetime import datetime, timedelta

# Configurações do banco
conn = psycopg2.connect(
    dbname="yakult",
    user="andre",
    password="pass",
    host="localhost",
    port="15432"
)
cursor = conn.cursor()

# Função para gerar dados fake
def gerar_dados(n, batch_start=5001):
    base_date = datetime(2025, 1, 1)
    for i in range(n):
        global_index = i + batch_start  # batch_start é o índice global do registro
        yield (
            global_index + 1,  # id_ticket único global
            random.randint(1, 100),  # id_tenant
            str(uuid.uuid4()),
            f"Workflow {random.choice(['A','B','C','D'])}",
            random.randint(1, 10),   # id_departamento
            f"Dept {random.randint(1,10)}",
            base_date + timedelta(days=random.randint(0, 365)),
            base_date + timedelta(days=random.randint(0, 365)),
            random.randint(0, 50),   # qt_interacoes
            bool(random.getrandbits(1)),
            str(uuid.uuid4()),
            datetime.now(),
            datetime.now(),
            bool(random.getrandbits(1)),
            f"Motivo {random.randint(1,5)}",
            f"CL{random.randint(1000,9999)}",
            f"TKT-{i+1:06}",
            f"Ticket de teste {i+1}",
            round(random.uniform(10, 1000), 2)
        )

# Script SQL (ajuste colunas conforme sua tabela real)
sql = """
INSERT INTO tickets (
    id_ticket,
    id_tenant,
    id_workflow,
    ds_workflow,
    id_departamento,
    ds_departamento,
    dt_criacao_ticket,
    dt_ultima_atualizacao,
    qt_interacoes,
    ic_cliente_respondeu,
    id_ticket_uuid,
    dt_sla_geral,
    dt_sla,
    ic_dentro_sla_geral,
    ds_motivo_contato,
    id_cliente,
    nm_ticket,
    ds_ticket,
    vl_crm_preco
) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

# Gerar e inserir 1 milhão em lotes
batch_size = 5001
total_registros = 1_000_000

for i in range(0, total_registros, batch_size):
    dados = list(gerar_dados(batch_size, batch_start=i))
    execute_batch(cursor, sql, dados, page_size=batch_size)
    conn.commit()
    print(f"Inseridos {i+batch_size} registros")

cursor.close()
conn.close()
print("✅ Finalizado: 1 milhão de registros inseridos.")
