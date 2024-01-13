"""
Aplicação GUI para renomear arquivos.Procura por um texto informado pelo usuário
e substitui a partir do começo dele até o final do nome do arquivo por outro texto
ex:
    encontrar por: .DVR
    substituir por: .mp4
    nome do arquivo é: jwe.DVR.JW.mp4
    nome do arquivo depois: jwe.mp4
"""

import os
from pathlib import Path
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog

from ttkthemes import ThemedStyle


class App:
    """
    Esta classe representa uma aplicação GUI para renomear arquivos.

    A classe App fornece métodos para inicializar a interface gráfica, selecionar uma pasta,
    renomear arquivos e exibir os nomes antigos e novos dos arquivos em uma tabela.
    """

    def __init__(self):
        """
        Inicializa a aplicação GUI para renomear arquivos.

        Esta função cria uma janela raiz Tkinter e define seu título e tamanho.
        Também cria um rótulo para exibir o caminho da pasta selecionada,
            um botão para selecionar o caminho da pasta,
        rótulos e campos de entrada para o texto a ser encontrado nos arquivos
            e o texto para substituí-lo,
        um botão para renomear os arquivos e uma tabela Treeview para exibir os
            nomes antigos e novos dos arquivos.

        Parâmetros:
            None

        Retorna:
            None
        """
        # configuração da janela
        self.root = tk.Tk()
        estilo = ThemedStyle(self.root)
        estilo.set_theme("black")

        self.root.configure(bg=estilo.lookup("TFrame", "background"))
        self.root.title("Renomear arquivos")
        self.root.geometry("600x400")

        # deixa responsivo
        # self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # label de pasta selecionada
        self.pasta_selecionada = ttk.Label(
            self.root, text="Selecione a pasta dos arquivos"
        )
        self.pasta_selecionada.grid(row=0, column=0, pady=5)

        # caminho padrão da pasta
        self.caminho = os.path.abspath("./arquivos")

        # botão para abrir file_dialog fica ao lado do label de pasta selecionada
        self.botao_abrir = ttk.Button(
            self.root,
            text="Caminho da pasta dos arquivos",
            command=self.abrir_dialogo,
        )
        self.botao_abrir.grid(row=0, column=1, padx=10, pady=5)

        # label e campo para o texto a ser encontrado
        self.label_encontrar = ttk.Label(
            self.root, text="Texto para encontrar nos arquivos:", justify="left"
        )
        self.label_encontrar.grid(row=1, column=0)

        self.entry_encontrar = ttk.Entry(self.root)
        self.entry_encontrar.insert(0, ".DVR")
        self.entry_encontrar.grid(row=1, column=1, padx=10, pady=10)

        # label e campo para o texto a ser substituído
        self.label_extensao = ttk.Label(
            self.root, text="Substituir do encontrar até o final por:", justify="left"
        )
        self.label_extensao.grid(row=2, column=0, pady=10)

        self.entry_extensao = ttk.Entry(self.root)
        self.entry_extensao.insert(0, ".mp4")
        self.entry_extensao.grid(row=2, column=1, padx=10, pady=10)

        # botão para listar os arquivos da pasta selecionada
        self.button_listar_arquivos = ttk.Button(
            self.root,
            text="Listar arquivos",
            command=self.listar_arquivos,
        )
        self.button_listar_arquivos.grid(row=3, column=0, pady=10)

        # texto para exibir os arquivos da pasta selecionada
        self.text_listar_arquivos = tk.Text(self.root, height=10, width=50)

        # botão para renomear os arquivos
        self.button_renomear = ttk.Button(
            self.root,
            text="Renomear",
            command=self.renomear_arquivos,
        )
        self.button_renomear.grid(row=3, column=1, padx=10, pady=10)

        # tabela para exibir os nomes antigos e novos
        self.tabela = ttk.Treeview(
            self.root, columns=("Nome antigo", "Nome atual"), show="headings"
        )

        self.tabela.heading("Nome antigo", text="Nome antigo")
        self.tabela.heading("Nome atual", text="Nome atual")

    def abrir_dialogo(self):
        """
        Abre um diálogo de seleção de diretório e atualiza o caminho do diretório selecionado
        no atributo self.caminho. Se nenhum diretório for selecionado, atualiza o texto de
        self.pasta_selecionada para "Nenhuma pasta selecionada". Caso contrário, atualiza o
        texto de self.pasta_selecionada para "Pasta selecionada: " seguido pelo caminho do
        diretório selecionado.

        Parâmetros:
            Nenhum

        Retorna:
            Nenhum
        """
        self.caminho = filedialog.askdirectory(
            initialdir=Path.home() / r"/Downloads",
            title="Selecione uma pasta",
        )

        if not self.caminho:
            self.pasta_selecionada.config(text="Nenhuma pasta selecionada")
        else:
            self.pasta_selecionada.config(text="Pasta selecionada: " + self.caminho)

    def pegar_pasta_selecionada(self):
        """
        Retorna o caminho do diretório selecionado.
        """
        if self.caminho:
            return self.caminho
        return None

    def listar_arquivos(self):
        """
        Lista todos os arquivos no diretório especificado.

        Essa função lista todos os arquivos no diretório especificado por `self.caminho`.
        Se `self.caminho` estiver vazio, nenhum arquivo será listado.

        Parâmetros:
            None

        Retorna:
            None
        """
        if self.caminho:
            self.tabela.grid_forget()  # "apagar" a tabela

            self.text_listar_arquivos.grid(
                row=4, column=0, columnspan=2, padx=10, pady=10
            )
            self.text_listar_arquivos.delete("1.0", tk.END)

            for arquivo in os.listdir(self.caminho):
                self.text_listar_arquivos.insert("end", arquivo + "\n")

    def renomear_arquivos(self):
        """
        Renomeia arquivos em um diretório específico,
        substituindo uma substring por uma nova extensão.
        Cria uma tabela Treeview para exibir os nomes antigos e novos dos arquivos,
        usando tkinter.

        Parâmetros:
            caminho (str): O caminho para o diretório que contém os arquivos.
            encontrar (str): A substring a ser substituída nos nomes dos arquivos.
            extensao (str): A nova extensão a ser adicionada aos nomes dos arquivos.

        Retorna:
            None
        """

        if self.caminho and self.entry_encontrar.get() and self.entry_extensao.get():
            self.text_listar_arquivos.grid_forget()  # "apagar" o texto de listagem de arquivos

            self.tabela.grid(
                row=4, column=0, columnspan=2, padx=10, pady=10, sticky="ew"
            )

            for arquivo in os.listdir(self.caminho):
                caminho_completo = os.path.join(self.caminho, arquivo)

                # o que o programa vai encontrar para substituir
                posicao_parentesis = arquivo.find(self.entry_encontrar.get())

                if posicao_parentesis != -1:
                    novo_nome = arquivo[:posicao_parentesis].strip()

                    # o programa vai substituir aquilo e colocar isso no final do nome do arquivo
                    novo_nome += str(self.entry_extensao.get())

                    if not novo_nome == arquivo:
                        self.tabela.insert("", "end", values=(arquivo, novo_nome))

                        novo_caminho = os.path.join(self.caminho, novo_nome)

                        os.rename(caminho_completo, novo_caminho)


if __name__ == "__main__":
    app = App()
    app.root.mainloop()
