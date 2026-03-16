from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime
import pandas as pd

class VendaSchema(BaseModel):
    nome: str
    end: str
    produto: str
    qtde: int
    valor: float
    data_pgto: datetime
    avista: str
    pago: str

    @validator('qtde', pre=True)
    def parse_qtde(cls, v):
        return int(v) if v not in (None, '', 'NaN') else 0

    @validator('valor', pre=True)
    def parse_valor(cls, v):
        try:
            return float(v)
        except Exception:
            return 0.0

    @validator('data_pgto', pre=True)
    def parse_data_pgto(cls, v):
        # Aceita formato "30-07-2025"
        try:
            return datetime.strptime(v, "%d-%m-%Y")
        except Exception:
            return datetime.today()


    @validator('nome', 'end', pre=True, always=True)
    def parse_strings(cls, v):
        # Se for NaN, None ou vazio, retorna string vazia
        if v in (None, '', 'NaN'):
            return ""
        return str(v)


def model_data(df):
   
    # df = df.rename(columns={

    # })

    # print(df.columns)


    
    # Valide e converta cada linha para o modelo Pydantic
    registros = [VendaSchema(**row) for row in df.to_dict(orient="records")]

    # Agora você pode usar os objetos validados ou exportar novamente para CSV
    df_validado = pd.DataFrame([r.dict() for r in registros])

    df_validado.to_csv("unido_renomeado.csv", index=False)

    return df_validado