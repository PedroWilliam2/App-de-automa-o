from pathlib import Path
from collections import defaultdict
from pypdf import PdfWriter


class PDFMerger:
    #caminho da pasta vem do front em main.py
    def __init__(self, pasta):
        self.pasta = Path(pasta)


        if not self.pasta.is_dir():
            raise NotADirectoryError(self.pasta)

        #se pasta PDFs Resultados não existe ele cria
        self.saida = self.pasta / "PDFs Resultados"
        self.saida.mkdir(exist_ok=True)

    def agrupar_pdfs(self):
        #salamaleco
        unidades = defaultdict(list)

        #preguiça de comentar essa parte
        #para cada arquivo que termine em .pdf
        for arquivo in self.pasta.glob("*.pdf"):
            #se não for um arquivo comum ele só pula não literalmente porque é um script 
            if not arquivo.is_file():
                continue

            nome = arquivo.stem

            #Usf é o padrão de inicio nos PDFs do trabalho então se n for ele pula
            if not nome.startswith("Usf "):
                continue

            #separa Unidade de paciente a partir de '-' 
            try:
                unidade, paciente = nome[4:].rsplit(" - ", 1)
            except ValueError:
                continue

            
            if unidade and paciente:
                unidades[unidade].append(arquivo)

        return unidades

    def juntar(self):
        unidades = self.agrupar_pdfs()
        resultados = []

        for unidade, arquivos in unidades.items():
            merger = PdfWriter()

            try:
                #se n der erro ele pega os arquivos e coloca em ordem alfabetica com *sorted
                for arquivo in sorted(arquivos):
                    merger.append(str(arquivo))

                destino = self.saida / f"Usf {unidade}.pdf"
                #escreve o novo arquivo PDF no local destinado
                merger.write(str(destino))

                resultados.append(destino)

            finally:
                #no fim fecha
                merger.close()

        return resultados
