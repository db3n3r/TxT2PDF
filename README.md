# TXT to PDF Converter

Script simples em Python para converter arquivos `.txt` em `.pdf`, mantendo o formato de lista, logs ou saídas de terminal.

O script recebe o arquivo `.txt` como parâmetro na execução e gera automaticamente um PDF com o mesmo nome, na mesma pasta do arquivo original.

---

## Exemplo

Entrada:

```bash
py .\convert.py .\2024_lista_arquivos.txt
```

Saída gerada:

```text
2024_lista_arquivos.pdf
```

---

## Requisitos

- Python 3 instalado
- Biblioteca `fpdf2`
- Fonte `DejaVuSansMono.ttf`

---

## Instalação

Instale a biblioteca necessária:

```bash
pip install fpdf2
```

Ou, no Windows:

```powershell
py -m pip install fpdf2
```

---

## Fonte necessária

Para preservar melhor o formato de listas, logs e saídas de terminal, o script usa uma fonte monoespaçada:

```text
DejaVuSansMono.ttf
```

Você pode baixar a fonte no projeto oficial DejaVu Fonts:

```text
https://dejavu-fonts.github.io/
```

Após baixar, coloque o arquivo `DejaVuSansMono.ttf` na mesma pasta do script.

Estrutura esperada:

```text
pasta-do-projeto/
├── convert.py
├── DejaVuSansMono.ttf
└── 2024_lista_arquivos.txt
```

---

## Como usar

Execute o script passando o arquivo `.txt` como argumento:

```powershell
py .\convert.py .\meuarquivo.txt
```

O PDF será criado automaticamente com o mesmo nome:

```text
meuarquivo.pdf
```

Também é possível passar o caminho completo:

```powershell
py .\convert.py "C:\Users\Usuario\Desktop\logs\arquivo.txt"
```

Nesse caso, o PDF será salvo na mesma pasta do arquivo `.txt`.

---

## Código do script

O código está no arquivo [`convert.py`](convert.py).

---

## Observações

Este conversor foi pensado principalmente para arquivos de texto com formato de lista, como:

- listagem de arquivos;
- logs de sistema;
- saídas de terminal;
- relatórios simples em `.txt`;
- arquivos com colunas alinhadas por espaço.

Para arquivos com linhas muito longas, o PDF é gerado em modo paisagem (`A4 Landscape`) e com fonte reduzida para preservar melhor o alinhamento.

---

## Ajustes opcionais

Caso as linhas ainda fiquem grandes demais, reduza o tamanho da fonte no script:

```python
pdf.set_font("DejaVuMono", size=6)
```

Caso queira aumentar um pouco a leitura:

```python
pdf.set_font("DejaVuMono", size=8)
```

---

## Licença

Uso livre para fins pessoais, técnicos e administrativos.
