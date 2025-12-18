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
from tkinter import filedialog, messagebox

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
        self.root.geometry("500x450")

        # deixa responsivo
        # self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # label de pasta selecionada
        self.pasta_selecionada = ttk.Label(
            self.root, text="Selecione a pasta dos arquivos"
        )
        self.pasta_selecionada.grid(row=0, column=0, padx=10, pady=5, sticky="w")

        # caminho padrão da pasta
        self.caminho = os.path.abspath("./arquivos")

        # botão para abrir file_dialog fica ao lado do label de pasta selecionada
        self.botao_abrir = ttk.Button(
            self.root,
            text="Caminho da pasta dos arquivos",
            command=self.abrir_dialogo,
        )
        self.botao_abrir.grid(row=0, column=1, padx=10, pady=5, sticky="we")

        # label e campo para o texto a ser encontrado
        self.label_encontrar = ttk.Label(
            self.root, text="Texto para encontrar nos arquivos:", justify="left"
        )
        self.label_encontrar.grid(row=1, column=0, padx=10, sticky="w")

        self.entry_encontrar = ttk.Entry(self.root)
        self.entry_encontrar.insert(0, ".DVR")
        self.entry_encontrar.grid(row=1, column=1, padx=10, pady=10, sticky="we")

        # label e combobox para o texto a ser substituído
        self.label_substituir = ttk.Label(
            self.root,
            text="Tipo de substituição:",
            justify="left",
        )
        self.label_substituir.grid(row=2, column=0, padx=10, sticky="w")

        self.opcoes_substituir = [
            "Substituir o que encontrar por",
            "Substituir o que encontrar até o final por",
        ]
        self.combobox_substituir = ttk.Combobox(
            self.root, values=self.opcoes_substituir, width=36, state="readonly"
        )
        self.combobox_substituir.grid(
            row=3, column=0, columnspan=2, padx=10, sticky="w"
        )
        self.combobox_substituir.set("Substituir o que encontrar por")

        # label e campo para o texto a ser substituído
        self.titulo_entry_substituir = ttk.Label(
            self.root, text="Texto para substituir:", justify="left"
        )
        self.titulo_entry_substituir.grid(row=2, column=1, padx=10, sticky="we")

        self.entry_substituir = ttk.Entry(self.root)
        self.entry_substituir.insert(0, ".mp4")
        self.entry_substituir.grid(row=3, column=1, padx=10, pady=10, sticky="we")

        # label e botão toggle para ativar ou não renomear e listar arquivos de subpastas também
        self.renomear_subpastas = False

        self.label_toggle_button = ttk.Label(
            self.root, text="Listar e renomear arquivos de subpastas"
        )
        self.label_toggle_button.grid(row=4, column=0, padx=10, sticky="w")

        self.toggle_foto = tk.PhotoImage(
            file="button_off.png",
        )
        self.toggle_button = tk.Button(
            self.root,
            image=self.toggle_foto,
            bg=estilo.lookup("TFrame", "background"),
            border=0,
            command=self.on,
        )
        self.toggle_button.grid(row=4, column=1, pady=10)

        # botão para listar os arquivos da pasta selecionada
        self.button_listar_arquivos = ttk.Button(
            self.root,
            text="Listar arquivos",
            command=self.listar_arquivos,
        )
        self.button_listar_arquivos.grid(row=5, column=0, padx=50, pady=10, sticky="w")

        # texto para exibir os arquivos da pasta selecionada
        self.text_listar_arquivos = tk.Text(self.root, height=10, width=50)

        # botão para renomear os arquivos
        self.button_renomear = ttk.Button(
            self.root,
            text="Renomear",
            command=self.renomear_arquivos,
        )
        self.button_renomear.grid(row=5, column=1, padx=10, pady=10)

        # tabela para exibir os nomes antigos e novos
        self.tabela = ttk.Treeview(
            self.root, columns=("Nome antigo", "Nome atual"), show="headings"
        )

        self.tabela.heading("Nome antigo", text="Nome antigo")
        self.tabela.heading("Nome atual", text="Nome atual")

        # scrollbar da tabela
        self.scrollbar = tk.Scrollbar(self.root, command=self.tabela.yview)

    def off(self):
        self.toggle_foto.config(file="button_off.png")
        self.toggle_button.config(command=self.on)
        self.renomear_subpastas = False

    def on(self):
        self.toggle_foto.config(file="button_on.png")
        self.toggle_button.config(command=self.off)
        self.renomear_subpastas = True
        messagebox.showinfo(
            "Atenção",
            "Ao ativar está opção os arquivos de subpastas serão listados e renomeados!\n"
            "Isso pode demorar muito ou fazer ações indesejadas!",
        )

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
            self.pasta_selecionada.config(
                text="Pasta selecionada"
            )  #: " + self.caminho)
            self.listar_arquivos()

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

            # scroll para a lista de arquivos
            scrollbar = tk.Scrollbar(self.root, command=self.text_listar_arquivos.yview)
            scrollbar.grid(row=6, column=2, padx=10, pady=10, sticky="ns")

            self.text_listar_arquivos.config(yscrollcommand=scrollbar.set)

            self.text_listar_arquivos.grid(
                row=6, column=0, columnspan=2, padx=10, pady=10, sticky="wesn"
            )
            self.text_listar_arquivos.delete("1.0", tk.END)

            if not self.renomear_subpastas:
                for arquivo in os.listdir(self.caminho):
                    if os.path.isfile(os.path.join(self.caminho, arquivo)):
                        self.text_listar_arquivos.insert("end", arquivo + "\n")

            else:
                for root, _, arquivos in os.walk(self.caminho):
                    for arquivo in arquivos:
                        if os.path.isfile(os.path.join(root, arquivo)):
                            self.text_listar_arquivos.insert("end", arquivo + "\n")

    def renomear_arquivos(self):
        """
        Renomeia arquivos em um diretório específico,
        substituindo uma substring por uma nova.
        Cria uma tabela Treeview para exibir os nomes antigos e novos dos arquivos,
        usando tkinter.

        Parâmetros:
            None

        Retorna:
            None
        """

        if (
            self.caminho
            and self.entry_encontrar.get()
            and self.combobox_substituir.get()
        ):
            self.text_listar_arquivos.grid_forget()  # "apagar" o texto de listagem de arquivos

            self.tabela.delete(*self.tabela.get_children())
            self.tabela.grid(
                row=6, column=0, columnspan=2, padx=10, pady=10, sticky="wesn"
            )
            self.tabela.configure(yscrollcommand=self.scrollbar.set)

            self.scrollbar.grid(row=6, column=2, padx=10, pady=10, sticky="ns")

            lista_arquivos = []
            if not self.renomear_subpastas:
                for arquivo in os.listdir(self.caminho):
                    if os.path.isfile(os.path.join(self.caminho, arquivo)):
                        lista_arquivos.append([self.caminho, arquivo])

            else:
                for root, _, arquivos in os.walk(self.caminho):
                    for arquivo in arquivos:
                        if os.path.isfile(os.path.join(root, arquivo)):
                            lista_arquivos.append([root, arquivo])

            for caminho, arquivo in lista_arquivos:
                if not os.path.isfile(os.path.join(caminho, arquivo)):
                    continue

                caminho_completo = os.path.join(caminho, arquivo)

                # o que o programa vai encontrar para substituir
                posicao_elemento = arquivo.find(self.entry_encontrar.get())

                if posicao_elemento == -1:
                    continue

                if self.combobox_substituir.get() == "Substituir o que encontrar por":
                    novo_nome = arquivo.replace(
                        self.entry_encontrar.get(), self.entry_substituir.get()
                    )

                else:
                    novo_nome = arquivo[:posicao_elemento].strip()

                    # o programa vai substituir aquilo e
                    # colocar isso no final do nome do arquivo
                    novo_nome += str(self.entry_substituir.get())

                if not novo_nome == arquivo:
                    self.tabela.insert("", "end", values=(arquivo, novo_nome))

                    novo_caminho = os.path.join(caminho, novo_nome)

                    os.rename(caminho_completo, novo_caminho)


if __name__ == "__main__":
    app = App()
    app.root.mainloop()
