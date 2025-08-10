import customtkinter
from pegar_moedas import nomes_moedas, conversoes_disponiveis
from pegar_cotacao import pegar_cotacao_moeda

customtkinter.set_default_color_theme("dark-blue")
tela = customtkinter.CTk()
tela.geometry("500x500")
tela.title("Conversor de moedas")
tela.configure(fg_color="#243447")

dic_conversoes_disponiveis = conversoes_disponiveis()

titulo = customtkinter.CTkLabel(tela, text="Conversor de Moedas", text_color="#F1C40F", font=("Segoe UI", 24, "bold"))
texto_moeda_origem = customtkinter.CTkLabel(tela, text="Selecione a moeda de origem", text_color="#EAEAEA", font=("Segoe UI", 16, "bold"))
texto_moeda_destino = customtkinter.CTkLabel(tela, text="Selecione a moeda de destino", text_color="#EAEAEA", font=("Segoe UI", 16, "bold"))

def carregar_moedas_destino(moeda_selecionada):
    lista_moedas_destino = dic_conversoes_disponiveis[moeda_selecionada]
    campo_moeda_destino.configure(values=lista_moedas_destino)
    campo_moeda_destino.set(lista_moedas_destino[0])

campo_moeda_origem = customtkinter.CTkOptionMenu(tela, values=list(dic_conversoes_disponiveis.keys()), command=carregar_moedas_destino, fg_color="#2F3E4F", button_color="#1ABC9C", text_color="#EAEAEA")
campo_moeda_destino = customtkinter.CTkOptionMenu(tela, values=["Selecione uma moeda de origem"], fg_color="#2F3E4F", button_color="#1ABC9C", text_color="#EAEAEA")

def converter_moeda():
    moeda_origem = campo_moeda_origem.get().upper().strip()
    moeda_destino = campo_moeda_destino.get().upper().strip()
    if moeda_origem and moeda_destino:
        try:
            cotacao = pegar_cotacao_moeda(moeda_origem, moeda_destino)
            texto_cotacao_moeda.configure(text=f"1 {moeda_origem} = {cotacao} {moeda_destino}")
        except Exception as e:
            texto_cotacao_moeda.configure(text=f"Erro: {e}")


botao_converter = customtkinter.CTkButton(tela, text="Converter", command=converter_moeda, fg_color="#2ECC71", text_color="white")

lista_moedas = customtkinter.CTkScrollableFrame(tela, fg_color="#2F3E4F")

texto_cotacao_moeda = customtkinter.CTkLabel(tela, text="")

moedas_disponiveis = nomes_moedas()
for codigo_moeda in moedas_disponiveis:
    nomes_moeda = moedas_disponiveis[codigo_moeda]
    texto_moeda = customtkinter.CTkLabel(lista_moedas, text=f"{codigo_moeda}: {nomes_moeda}", text_color="#EAEAEA")
    texto_moeda.pack()



titulo.pack(padx=10, pady=10)
texto_moeda_origem.pack(padx=10, pady=6)
campo_moeda_origem.pack(padx=10, pady=2)
texto_moeda_destino.pack(padx=10, pady=6)
campo_moeda_destino.pack(padx=10, pady=2)
botao_converter.pack(padx=10, pady=30)
texto_cotacao_moeda.pack(padx=10, pady=10)
lista_moedas.pack(padx=10, pady=10)


tela.mainloop()