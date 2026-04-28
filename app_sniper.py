import streamlit as st
import pandas as pd
import requests
import time

# Link do seu Firebase
FIREBASE_URL = "https://app-do-sniper-robor-trader-default-rtdb.firebaseio.com/operacoes.json"

st.set_page_config(page_title="Sniper Bot Control", page_icon="🎯")

st.title("🎯 Painel Sniper - Caio Prime")
st.markdown("---")

def buscar_dados():
    try:
        response = requests.get(FIREBASE_URL)
        if response.status_code == 200:
            return response.json()
    except:
        return None
    return None

dados = buscar_dados()

if dados:
    # Organiza os dados em uma tabela
    df = pd.DataFrame.from_dict(dados, orient='index')
    
    # Colunas em destaque
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Saldo Atual", f"R$ {df['saldo'].iloc[-1]}")
    with col2:
        st.metric("Última Operação", df['ativo'].iloc[-1])

    st.subheader("📊 Histórico de Entradas")
    st.dataframe(df.sort_index(ascending=False), use_container_width=True)
else:
    st.info("Aguardando o robô realizar a primeira operação para exibir os dados...")

# Atualização automática simples
time.sleep(10)
st.rerun()