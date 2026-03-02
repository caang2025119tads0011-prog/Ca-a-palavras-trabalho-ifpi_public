import tkinter as tk #importa biblioteca de interface
import random #importa biblioteca random

tamanho = 12  #tamanho pré-definido
palavra = ["PYTHON","ALUNO", "PROFESSOR", "INFORMATICA", "LINGUAGEM"] 

def criarMatriz():
    return [["" for _ in range(tamanho)] for _ in range(tamanho)] # cria as linhas e colunas da matriz com a quantidade definidas pela variavel tamanho (lista de listas)

def porLetras(matriz):
    for linha in range(tamanho): #percorre linhas
        for coluna in range(tamanho): #percorre colunas
            if matriz[linha][coluna] == "": #verifica se estão vazias
                matriz[linha][coluna] = random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ") #randon choice escolhe um caractere aleatório em uma string ou lista

def colocarPalavras(matriz, palavra_atual):
    direcoes = [   #lista que contém as direções
        (0,1),   # horizontal
        (1,0),   # vertical
        (1,1),   # diagonal
        (1,-1),  # diagonal inversa
    ]

    random.shuffle(direcoes) # random shuffle não tem retorno, pois sua função é embaralhar a ordem dos itens da lista direções

    for direcao_linha, direcao_coluna in direcoes: #percorre as direções
        linha = random.randint(0, tamanho - 1) #escolhe posição aleatória da linha
        coluna = random.randint(0, tamanho - 1) #escolhe posição aleatória da coluna

        fimLinha = linha + direcao_linha * (len(palavra_atual) - 1) #calcula a posiçao onde a palavra acaba na linha 
        fimColuna = coluna + direcao_coluna * (len(palavra_atual) - 1) #calcula a posiçao onde a palavra acaba na coluna

        if not (0 <= fimLinha < tamanho and 0 <= fimColuna < tamanho): #verifica se sai da tabela
            while True:
                linha = random.randint(0, tamanho - 1) #escolhe posição aleatória da linha
                coluna = random.randint(0, tamanho - 1) #escolhe posição aleatória da coluna

                fimLinha = linha + direcao_linha * (len(palavra_atual) - 1) #calcula a posiçao onde a palavra acaba na linha 
                fimColuna = coluna + direcao_coluna * (len(palavra_atual) - 1) #calcula a posiçao onde a palavra acaba na coluna
                if (0 <= fimLinha < tamanho and 0 <= fimColuna < tamanho): #verifica se sai da tabela
                    
                    break

        valido = True 
        for k in range(len(palavra_atual)): #percorre a quantidade de letras da palavra
            l = linha + direcao_linha * k # mesmo calculo so que verifica a posição de cada letra (difirente da anterior que so calcula a última)
            c = coluna + direcao_coluna * k
            if matriz[l][c] not in ("", palavra_atual[k]): #verifica se ocupou um lugar vazio
                valido = False
                break

        if valido:
            posicoes = []
            for k in range(len(palavra_atual)):
                l = linha + direcao_linha * k
                c = coluna + direcao_coluna * k
                matriz[l][c] = palavra_atual[k] #adiciona as letras as posições
                posicoes.append((l, c)) # adiciona as posições das letras as listas posições e retorna
            return posicoes

    return [] #retorna lista

class interfaceJogo:
    def __init__(self, root): #construtor com janela como parametro(root)
        self.root = root
        self.root.title("Caça-Palavras") #titulo da janela

        self.canvas = tk.Canvas(root, width=360, height=360) #cria area do desenho
        self.canvas.grid(row=0, column=0, rowspan=3)

        self.palavras = tk.Label( #cria a lista de palavras
            root,
            text="PALAVRAS:\n" + "\n".join(palavra),
            font=("Arial", 12),
            justify="left"
        )
        self.palavras.grid(row=0, column=1, sticky="nw")

        self.palavras_encontradas = tk.Label( #cria a lista de palavras encontradas
            root,
            text="ENCONTRADAS:",
            font=("Arial", 12, "bold")
        )
        self.palavras_encontradas.grid(row=1, column=1, sticky="nw")

        self.lista_encontradas = tk.Label(
            root,
            text="",
            font=("Arial", 12),
            justify="left"
        )
        self.lista_encontradas.grid(row=2, column=1, sticky="nw")

        self.botao_novo = tk.Button( # cria botão novo jogo
            root,
            text="Novo Jogo",
            command=self.gerarNovoJogo
        )
        self.botao_novo.grid(row=4, column=0)

        self.botao_sair = tk.Label( # cria botão sair
            root,
            text="Sair (duplo clique)",
            font=("Arial", 12)
        )
        self.botao_sair.grid(row=6, column=6)
        self.botao_sair.bind("<Double-Button-1>", lambda e: root.destroy()) #define como é para ser clicado e sua função

        self.canvas.bind("<ButtonPress-1>", self.verificarClique) #pressionar
        self.canvas.bind("<B1-Motion>", self.verificarClique) #segurar
        self.canvas.bind("<ButtonRelease-1>", lambda event: self.confirmaPalavra()) #soltar

        

        self.gerarNovoJogo() #inicializa o jogo

    def gerarNovoJogo(self):
        self.Matriz = criarMatriz() #guarda o retorno da função
        self.posicoes_palavras = {} #cria set
        self.encontradas = [] #cria lista
        self.letras_marcadas=[] #cria lista

        for p in palavra: # percorre palavra e adiciona na matriz
            pos = colocarPalavras(self.Matriz, p)
            self.posicoes_palavras[p] = pos

        porLetras(self.Matriz) # chama as funções
        self.desenhar() 
        self.atualizar_encontradas()

    def desenhar(self):
        self.canvas.delete("all") # a cada repetição o canvas apaga e refaz
        self.textos = {} #dicionario para guardar textos

        for i in range(tamanho): #percorre linha(i) e coluna(j)
            for j in range(tamanho):
                x = j * 30 + 15 #caucula a posição x e y(30 é pixels de largura. x = 15 j=0; x = 45 j = 1; x = 75 j = 2 e por ai vai)
                y = i * 30 + 15
                letra = self.Matriz[i][j] #Pegar letra da matriz
                t = self.canvas.create_text(x, y, text=letra, font=("Arial", 14)) #Criar texto no canvas
                self.textos[(i, j)] = t #Guardar no dicionário

    def verificarClique(self, event):
        #Converte pixel em posição da matriz
        col = event.x // 30 #ex: col = 95 // 30 = 3
        lin = event.y // 30 #ex: lin = 120 // 30 = 4

        if not (0 <= lin < tamanho and 0 <= col < tamanho): #vereifica se não passou da matriz
            return

        pos = (lin, col) #salva as posições

        # primeira letra
        if not self.letras_marcadas: #verifica se já está marcada
            self.letras_marcadas.append(pos) #adiciona a letras marcadas
            self.inicio_selecao = pos #salva a posição
            self.canvas.itemconfig(self.textos[pos], fill="blue") #pinta as marcadas com azul
            return #para a função após marcar
        # estiver arrastando
        lin0, col0 = self.inicio_selecao #recupera o inicio

        dlin = lin - lin0 #caucula a diferença do primeiro com o atual
        dcol = col - col0

        # normalizar direção
        if dlin != 0: 
            dlin = dlin // abs(dlin) # o resultado vai sempre ser -1 , 0 e 1, mantendo o caminho correto
        if dcol != 0:
            dcol = dcol // abs(dcol) #abs é valor absoluto, ou seja, sempre positivo e inteiro

        # limpar seleção anterior
        for p in self.letras_marcadas:
            self.canvas.itemconfig(self.textos[p], fill="black")

        self.letras_marcadas.clear()

        # reconstruir linha correta
        lin_atual = lin0#começar do inicio
        col_atual = col0

        while True: #repetição infinita
            pos_atual = (lin_atual, col_atual) 
            self.letras_marcadas.append(pos_atual) #adiciona a posição atual em letras marcadas
            self.canvas.itemconfig(self.textos[pos_atual], fill="blue") #pinta de azul

            if pos_atual == pos:#finaliza se estiver igual(se estiver igual ele chegou no destino)
                break
                # se não estiver ele recalcula para chegar ao destino
            lin_atual += dlin
            col_atual += dcol

            if not (0 <= lin_atual < tamanho and 0 <= col_atual < tamanho):#verifica se saiu da matriz
                break

        
    
    def confirmaPalavra(self):
        if not self.letras_marcadas: #verifica se há alguma letra selecionada
            return

        selecionadas = set(self.letras_marcadas) #cria set para que não precise selecionar na ordem exata
        acertou = False #booleano para condições

        for palavra_atual, posicoes in self.posicoes_palavras.items(): #percorre todas as palavras
            if not posicoes or palavra_atual in self.encontradas: #verifica se já foi encontrada
                continue

            if selecionadas == set(posicoes): #verifica se a palavra selecionada está na poisição de uma das palavras
                for p in posicoes:
                    self.canvas.itemconfig(self.textos[p], fill="green")#marca com verde

                self.encontradas.append(palavra_atual) #adiciona a palavra encontrada em encontradas
                self.atualizar_encontradas() #chama a função para atualizar a lista encontradas
                acertou = True
                break

        if not acertou: #verifica se acertou
            for p in self.letras_marcadas: #percorre letras marcadas
                self.canvas.itemconfig(self.textos[p], fill="red") #marca vermelho se estiver errado

        self.letras_marcadas.clear()#limpa as letras marcadas
        
          


                
                

    def atualizar_encontradas(self):
        texto = "\n".join(self.encontradas)#adiciona em encontradas
        self.lista_encontradas.config(text=texto)#expõe elas na interface
        

root = tk.Tk() #Cria a janela principal do programa.
app = interfaceJogo(root) #Cria o jogo dentro da janela.

root.mainloop()  #Ela inicia o loop da interface gráfica.
