
import pandas as pd
import os
import datetime as dt    

import gspread
from gspread_dataframe import set_with_dataframe, get_as_dataframe

# Autenticação
from credencial.credencial_gcp import my_credencial


def connect():
    # os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = '/app/.ssh/my-chave-gcp-devsamelo2.json'
    gc = gspread.service_account(filename=os.environ["GOOGLE_APPLICATION_CREDENTIALS"])

    return gc

def generate_process(sheet_name="", tab_name=""):
 
    # Abra a planilha pelo nome
    sh = connect().open(sheet_name)

    worksheet = sh.worksheet(tab_name)  # ou sh.worksheet("NomeDaAba")

    # Lê os dados como DataFrame
    df = get_as_dataframe(worksheet, evaluate_formulas=True)

    print(f"TOTAL DE LINHAS EXTRATO: {len(df)}", "\n")

    return df
