import streamlit as st
2
 
3
st.title("Conversor Excel para PDF Executivo")
4
 
5
arquivo = st.file_uploader(
6
"Selecione um arquivo Excel",
7
type=["xlsx", "xls"]
8
)
9
 
10
if arquivo:
11
st.success("Arquivo carregado com sucesso!")
12
st.write("Pronto para processar o Excel.")
