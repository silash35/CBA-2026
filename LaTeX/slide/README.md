# Compilação do Template CBA 2026

Este repositório contém o código-fonte em LaTeX para o artigo do CBA 2026. A compilação do documento e da bibliografia (via `biber`) é automatizada utilizando um **Makefile**.

## Pré-requisitos

Certifique-se de ter uma distribuição LaTeX instalada (como TeX Live, MiKTeX ou MacTeX) que inclua os seguintes utilitários no seu terminal:

* `pdflatex` (compilador LaTeX)
* `biber` (gerenciador de bibliografia moderno)
* `make` (ferramenta de automação de compilação)

No Linux/Ubuntu, você pode instalar o `make` executando:
```bash
sudo apt update && sudo apt install build-essential
```

## Como Compilar

O processo de compilação exige múltiplas passagens para resolver corretamente as citações cruzadas, referências e a bibliografia. O `Makefile` resolve isso automaticamente.

Abra o terminal na pasta do projeto e utilize os seguintes comandos:

### 1. Compilar o PDF completo
Gera o arquivo `template_slides_cba2026.pdf` executando o ciclo completo (`pdflatex` ➔ `biber` ➔ `pdflatex` ➔ `pdflatex`):
```bash
make
```

### 2. Limpar arquivos temporários
Remove os arquivos auxiliares gerados durante a compilação (como `.aux`, `.log`, `.bbl`, `.bcf`, etc.), mantendo apenas o PDF final:
```bash
make clean
```

### 3. Limpeza total (Reset)
Remove todos os arquivos temporários **e também** o PDF gerado, deixando a pasta totalmente limpa:
```bash
make distclean
```

## Estrutura do Ciclo de Compilação

Caso queira entender o que o `Makefile` faz por baixo dos panos, o ciclo manual equivalente seria:

1. `pdflatex template_slides_cba2026` ➔ Cria os registros iniciais e identifica as citações.
2. `biber template_slides_cba2026` ➔ Processa o arquivo `.bib` e gera os dados da bibliografia.
3. `pdflatex template_slides_cba2026` ➔ Incorpora a bibliografia gerada no texto.
4. `pdflatex template_slides_cba2026` ➔ Ajusta as numerações finais e referências cruzadas.