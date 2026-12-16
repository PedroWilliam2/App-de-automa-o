
import customtkinter as ctk
from tkinter import filedialog, messagebox
from pathlib import Path
from back import PDFMerger


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("PDF Merger")
        self.geometry("800x500")
        self.minsize(650, 400)

        self.config_file = Path(__file__).parent / "pasta_padrao.txt"
        self.pasta_selecionada = self.carregar_pasta()

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        # Área superior
        self.topo = ctk.CTkFrame(self, fg_color="transparent")
        self.topo.pack(fill="x", padx=35, pady=(45, 30))

        self.botao_arq = ctk.CTkButton(
            self.topo,
            text="Selecionar pasta",
            width=150,
            height=38,
            command=self.selecionar_pasta
        )
        self.botao_arq.pack(side="left", padx=(0, 15))

        self.texto = ctk.CTkLabel(
            self.topo,
            text=self.pasta_selecionada or "Pasta não selecionada",
            font=("Arial", 14),
            anchor="w"
        )
        self.texto.pack(side="left", fill="x", expand=True)

        # Procedimento
        self.procedimento = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.procedimento.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=10
        )

        #essas são as etapas que o back coloquei só pra preencher a tela com alguma coisa
        etapas = [
            "Localizar todos os arquivos PDF da pasta.",
            "Separar os documentos pelo nome de cada USF.",
            "Unificar os documentos de cada unidade.",
        ]

        for etapa in etapas:
            linha = ctk.CTkFrame(
                self.procedimento,
                fg_color="transparent"
            )
            linha.pack(fill="x", pady=12)

            ctk.CTkLabel(
                linha,
                text=etapa,
                font=("Arial", 15),
                anchor="w"
            ).pack(fill="x")

            ctk.CTkFrame(
                linha,
                height=2,
                fg_color="gray70"
            ).pack(fill="x", pady=(12, 0))

        # Rodapé
        self.rodape = ctk.CTkFrame(self, fg_color="transparent")
        self.rodape.pack(fill="x", padx=35, pady=30)

        ctk.CTkLabel(
            self.rodape,
            #nem sei pq coloquei isso
            text="سلاماليكوس في مرآبي",
            font=("Arial", 13)
        ).pack(side="left")

        self.botao_organizar = ctk.CTkButton(
            self.rodape,
            text="Organizar PDFs",
            width=160,
            height=42,
            command=self.organizar
        )
        self.botao_organizar.pack(side="right")

    def carregar_pasta(self):
        if self.config_file.exists():
            return self.config_file.read_text(
                encoding="utf-8"
            ).strip()

        return ""

    def salvar_pasta(self):
        self.config_file.write_text(
            self.pasta_selecionada,
            encoding="utf-8"
        )

    def selecionar_pasta(self):
        pasta = filedialog.askdirectory(
            title="Selecione a pasta dos documentos",
            initialdir=self.pasta_selecionada or None
        )

        if not pasta:
            return

        self.pasta_selecionada = pasta
        self.texto.configure(text=pasta)
        self.salvar_pasta()

    def organizar(self):
        if not self.pasta_selecionada:
            messagebox.showwarning(
                "Atenção",
                "Selecione uma pasta primeiro!"
            )
            return

        if not Path(self.pasta_selecionada).is_dir():
            messagebox.showerror(
                "Erro",
                "A pasta selecionada não existe mais."
            )
            return

        try:
            merger = PDFMerger(self.pasta_selecionada)
            resultados = merger.juntar()

            if not resultados:
                messagebox.showinfo(
                    "Nenhum arquivo encontrado",
                    "Não foram encontrados PDFs válidos para organizar."
                )
                return

            messagebox.showinfo(
                "Sucesso!",
                f"{len(resultados)} PDFs consolidados com sucesso!\n\n"
                f"Local: {self.pasta_selecionada}/PDFs Consolidados"
            )

        except Exception as erro:
            messagebox.showerror(
                "Erro ao organizar",
                str(erro)
            )


if __name__ == "__main__":
    app = App()
    app.mainloop()
