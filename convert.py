from fpdf import FPDF
import sys
import os

if len(sys.argv) < 2:
    print("Uso correto:")
    print("py convert.py meuarquivo.txt")
    sys.exit(1)

arquivo_txt = sys.argv[1]

if not os.path.isfile(arquivo_txt):
    print(f"Erro: arquivo não encontrado: {arquivo_txt}")
    sys.exit(1)

nome_base, _ = os.path.splitext(arquivo_txt)
arquivo_pdf = nome_base + ".pdf"

pasta_script = os.path.dirname(os.path.abspath(__file__))
fonte_ttf = os.path.join(pasta_script, "DejaVuSansMono.ttf")

if not os.path.isfile(fonte_ttf):
    print(f"Erro: fonte não encontrada: {fonte_ttf}")
    print("Coloque o DejaVuSansMono.ttf na mesma pasta do script.")
    sys.exit(1)

# Página em paisagem para caber melhor listas longas
pdf = FPDF(orientation="L", unit="mm", format="A4")
pdf.set_auto_page_break(auto=True, margin=10)
pdf.add_page()

pdf.add_font("DejaVuMono", "", fonte_ttf)
pdf.set_font("DejaVuMono", size=7)

largura_util = pdf.w - pdf.l_margin - pdf.r_margin

with open(arquivo_txt, "r", encoding="utf-8", errors="replace") as arquivo:
    for linha in arquivo:
        linha = linha.rstrip("\n").replace("\t", "    ")

        if not linha:
            pdf.ln(4)
            continue

        # Mantém o formato original da lista
        pdf.multi_cell(
            w=largura_util,
            h=3.5,
            text=linha,
            new_x="LMARGIN",
            new_y="NEXT"
        )

pdf.output(arquivo_pdf)

print(f"PDF gerado com sucesso: {arquivo_pdf}")
