import streamlit as st
from supabase import create_client, Client
import time
URL = st.secrets["SUPABASE_URL"]
KEY = st.secrets["SUPABASE_KEY"]

supabase: Client = create_client(URL,KEY)

# Criar Registros
def add_alunos(Nome, email, cidade):
    supabase.table("alunos").insert({
        "email": email,
        "cidade" :cidade
    }).execute ()

# Ler dados da tabela
def get_alunos():
    resposta = supabase.table("alunos").select("*").order("nome").execute()
    return resposta.data

#Updates na tabela
def update_alunos(id, nome, email, cidade):
    supabase.table("alunos").update({
        "nome" : nome,
        "email" : email,
        "cidade" : cidade
    }).eq ("id",id).execute()


#Delete
def delete_aluno(id):
    supabase.table("alunos").delete().eq("id",id).execute()

#Iniciando com o Streamlit
st.title ("Aprendendo CRUD")

read_alunos, create_aluno, atualizar_alunos, deletar_aluno =st.tabs(["Ver Alunos","Criar Alunos","Atualizar_alunos","Deletar_Aluno"])
with read_alunos:
    alunos = get_alunos()
    if alunos:
        for x in alunos:
            st.write(f"**{x["nome"]}**-- {x["email"]}**--{x["cidade"]}")

with create_aluno:
    with st.form("nome_aluno"):
        nome = st.text_input("Nome")
        email = st.text_input("Email")
        cidade = st.text_input("Cidade")
        if st.form_submit_button("Adicionar"):
            if nome and email:
                add_alunos(nome, email, cidade)
                st.success(f"O {nome} foi salvo com sucesso")
                time.sleep(20)
                st.rerun()
            else:
                st.warning("Nome e email são obrigatórios")


with atualizar_alunos:
    alunos = get_alunos()

    if not alunos:
        st.info("Nenhum Aluno para editar")
    else:
        opcoes = {} #dict
        chaves = [] #List

        for aluno in alunos:
            chaves_unica = aluno["nome"] +" (" +aluno["email"] + ")" #Armazenamento dentro 
            opcoes[chaves_unica]= aluno
            chaves.append(chaves_unica)

        aluno_selecionado = st.selectbox(
            "Selecione",
            chaves,
            key="edit_select"
        )

        aluno_selecionado_para_atualizar = opcoes[aluno_selecionado]
    
        with st.form("form_editar"):
            novo_nome = st.text_input("Nome", value = aluno_selecionado_para_atualizar["nome"])
            novo_email = st.text_input("Email", value=aluno_selecionado_para_atualizar["email"])
            novo_cidade = st.text_input("Cidade", value=aluno_selecionado_para_atualizar["cidade"])

            if st.form_submit_button("Salvar"):
                update_alunos(aluno_selecionado_para_atualizar["id"], novo_nome, novo_email, novo_cidade)
                st.success("dados de aluno Atualizado")
                st.rerun()

with deletar_aluno:
    alunos = get_alunos()

    if not alunos:
        st.info("Nenhum aluno selecionado para excluir")
    else:
        opcoes = {}
        chaves = []
    
    for aluno in alunos :
        chaves_unica = aluno["nome"] +" (" + aluno["email"]+ ")"
        opcoes[chaves_unica]= aluno
        chaves.append(chaves_unica)

    selecionado = st.selectbox(
        "Selecione o Aluno",
        chaves,
        key = "del_select"
    )

    aluno_selecionado = opcoes[selecionado]

    st.warning("Voce esta prestes a excluir : **" + aluno_selecionado["nome"])

    if st.button("Excluir",type="primary"):
        delete_aluno(aluno_selecionado["id"])
        st.success("Aluno excluido")
        time.sleep(10)
        st.rerun()



##            st.write(opcoes[chave
# Dicionário
# chave e value
# {"email" : "iago.braz@gmail.com"}