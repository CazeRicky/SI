import tkinter as tk
from tkinter import messagebox
import random #embaralhar

#CC - > Cifra de Cesar
#CM -> Cifra Monoalfabetica

#Def de funções 

#Gera chave aleatoria CM
def gerar_chave_aleatoria():
    alfabeto = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    random.shuffle(alfabeto) #embaralha tudo
    chave_nova = "".join(alfabeto) #junta tudo de novo numa string
    
    #limpa a caixa e bota a nova chave
    entry_chave.delete(0, tk.END)
    entry_chave.insert(0, chave_nova)
    
    #ja muda a selecao pra mono pra facilitar a vida
    var_cifra.set("mono")

#Proc texto
def processar_texto():
    tipo_cifra = var_cifra.get()
    modo = var_modo.get()
    chave = entry_chave.get()
    texto_entrada = text_entrada.get("1.0", tk.END).strip()

    #barrar se tiver vazio
    if texto_entrada == "":
        messagebox.showwarning("Aviso", "Por favor, insira uma mensagem.")
        return

    if chave == "":
        messagebox.showwarning("Aviso", "Por favor, insira uma chave.")
        return

    texto_saida = ""
    alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    #Busca CC
    if tipo_cifra == "cesar":
        #tem que ser int
        try:
            deslocamento = int(chave)
        except ValueError:
            messagebox.showerror("Erro", "A chave tem que ser um número inteiro!")
            return

        for letra in texto_entrada:
            if letra.upper() in alfabeto:
                
                #salva pra arrumar no final
                eh_maiuscula = False
                if letra.isupper() == True:
                    eh_maiuscula = True
                
                #pos no alfabeto
                posicao_atual = alfabeto.find(letra.upper())
                
                #vai e volta
                if modo == "criptografar":
                    nova_posicao = posicao_atual + deslocamento
                else:
                    nova_posicao = posicao_atual - deslocamento
                
                #loop do alfabeto
                while nova_posicao > 25:
                    nova_posicao = nova_posicao - 26
                while nova_posicao < 0:
                    nova_posicao = nova_posicao + 26
                    
                nova_letra = alfabeto[nova_posicao]
                
                #retorna tamanho certo
                if eh_maiuscula == True:
                    texto_saida = texto_saida + nova_letra
                else:
                    texto_saida = texto_saida + nova_letra.lower()
            else:
                #copia pontuacao/espaco
                texto_saida = texto_saida + letra

    #Busca CM
    elif tipo_cifra == "mono":
        #barrar se tiver numero
        if chave.isalpha() == False:
            messagebox.showerror("Erro", "A chave só pode ter letras!")
            return

        #limpa letras repetidas
        chave_limpa = ""
        for letra in chave:
            letra_maiuscula = letra.upper()
            if letra_maiuscula not in chave_limpa:
                chave_limpa = chave_limpa + letra_maiuscula
                
        #junta o resto
        alfabeto_cifra = chave_limpa
        for letra in alfabeto:
            if letra not in alfabeto_cifra:
                alfabeto_cifra = alfabeto_cifra + letra
                
        #substituindo
        for letra in texto_entrada:
            if letra.upper() in alfabeto:
                
                eh_maiuscula = False
                if letra.isupper() == True:
                    eh_maiuscula = True
                    
                letra_upper = letra.upper()
                
                if modo == "criptografar":
                    posicao = alfabeto.find(letra_upper)
                    nova_letra = alfabeto_cifra[posicao]
                else:
                    posicao = alfabeto_cifra.find(letra_upper)
                    nova_letra = alfabeto[posicao]
                    
                #mantem maiuscula ou minuscula
                if eh_maiuscula == True:
                    texto_saida = texto_saida + nova_letra
                else:
                    texto_saida = texto_saida + nova_letra.lower()
            else:
                texto_saida = texto_saida + letra

    #retorna resultado na tela
    text_saida.delete("1.0", tk.END)
    text_saida.insert(tk.END, texto_saida)

#exec e comparacao
#Config da tela (deixar bonito só)
root = tk.Tk()
root.title("Criptografia: César & Monoalfabética")
root.geometry("500x650") #aumentei um pouco a altura pra caber o botao novo
root.configure(padx=20, pady=20)

titulo = tk.Label(root, text="Cazé na cripto", font=("Arial", 16, "bold"))
titulo.pack(pady=10)

#Tipo
frame_cifra = tk.LabelFrame(root, text="Escolha a Cifra:", padx=10, pady=10)
frame_cifra.pack(fill="x", pady=5)
var_cifra = tk.StringVar(value="cesar") #padrao cesar
botao_cesar = tk.Radiobutton(frame_cifra, text="Cesar (Chave é Numero int)", variable=var_cifra, value="cesar")
botao_cesar.pack(anchor="w")
botao_mono = tk.Radiobutton(frame_cifra, text="Monoalfabética (Chave é um alfabeto)", variable=var_cifra, value="mono")
botao_mono.pack(anchor="w")

#Acao
frame_modo = tk.LabelFrame(root, text="O que você quer fazer?", padx=10, pady=10)
frame_modo.pack(fill="x", pady=5)
var_modo = tk.StringVar(value="criptografar")
botao_cripto = tk.Radiobutton(frame_modo, text="Criptografar", variable=var_modo, value="criptografar")
botao_cripto.pack(anchor="w")
botao_descripto = tk.Radiobutton(frame_modo, text="Descriptografar", variable=var_modo, value="descriptografar")
botao_descripto.pack(anchor="w")

#isso é os parametros
frame_chave = tk.Frame(root)
frame_chave.pack(fill="x", pady=10)
label_chave = tk.Label(frame_chave, text="Digite a Chave:")
label_chave.pack(anchor="w")
entry_chave = tk.Entry(frame_chave, width=50)
entry_chave.pack(fill="x", pady=(0, 5))

#botaozinho pra gerar a chave aleatoria
botao_gerar_chave = tk.Button(frame_chave, text="Gerar Chave Aleatória (CM)", command=gerar_chave_aleatoria, font=("Arial", 8))
botao_gerar_chave.pack(anchor="w")

#entrada
frame_entrada = tk.Frame(root)
frame_entrada.pack(fill="x", pady=10)
label_entrada = tk.Label(frame_entrada, text="4. Digite a Mensagem:")
label_entrada.pack(anchor="w")
text_entrada = tk.Text(frame_entrada, height=5, width=50)
text_entrada.pack(fill="x")

#exec botao
botao_executar = tk.Button(root, text="PROCESSAR TEXTO", command=processar_texto, bg="blue", fg="white", font=("Arial", 10, "bold")) #deixei azul o botao
botao_executar.pack(pady=15)

#result
frame_saida = tk.Frame(root)
frame_saida.pack(fill="x", pady=5)
label_saida = tk.Label(frame_saida, text="Resultado:")
label_saida.pack(anchor="w")
text_saida = tk.Text(frame_saida, height=5, width=50)
text_saida.pack(fill="x")

root.mainloop()