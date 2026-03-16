import psycopg2
import uuid
import random
import csv
from datetime import datetime, timedelta

# Configurações do banco
conn = psycopg2.connect(
    dbname="seubanco",
    user="postgres",
    password="sua_senha",
    host="localhost",
    port="5432"
)
cursor = conn.cursor()

# Criar CSV temporário
with open("dados.csv", "w", newline="") as f:
    writer = csv.writer(f)
    base_date = datetime(2025, 1, 1)
    for i in range(1_000_000):
        writer.writerow([
            i + 1,
            random.randint(1, 100),
            str(uuid.uuid4()),
            f"Workflow {random.choice(['A','B','C','D'])}",
            random.randint(1, 10),
            f"Dept {random.randint(1,10)}",
            (base_date + timedelta(days=random.randint(0, 365))).date(),
            (base_date + timedelta(days=random.randint(0, 365))).date(),
            random.randint(0, 50),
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
        ])

# Usar COPY para inserir rápido
with open("dados.csv", "r") as f:
    cursor.copy_from(f, "tickets", sep=",", null="")

conn.commit()
cursor.close()
conn.close()
print("🚀 Finalizado: 1 milhão de registros inseridos via COPY.")
