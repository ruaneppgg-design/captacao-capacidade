# Captação de recursos × capacidade técnica municipal

Dissertação do MPGPP (FGV EAESP). Pergunta e desenho em `docs/dossie.md`.

## Onde fica cada coisa
| O quê | Onde |
|---|---|
| Código e documentação | Este repositório (GitHub, privado) |
| Dados brutos | `data/raw/` em cada máquina; cópia compactada no Google Drive ("Mestrado – dados brutos") |
| Dados tratados | Recriados rodando `src/01_limpar.py` |
| Texto da dissertação | Google Docs / Word, fora daqui |

**Não coloque esta pasta no OneDrive, no Google Drive nem em pasta de rede.** O Git e a sincronização brigam pelos mesmos arquivos.

## Primeira vez numa máquina (Windows / PowerShell)
```powershell
cd $env:USERPROFILE
mkdir projetos; cd projetos
git clone <endereço-do-repositório> captacao-capacidade
cd captacao-capacidade
py -V:3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe setup_projeto.py criar --raiz .
```
Depois: baixe o arquivo compactado do Google Drive e descompacte em `data\raw\`.

## Rodar
```powershell
.\.venv\Scripts\python.exe src\01_limpar.py
.\.venv\Scripts\python.exe src\02_exportar_excel.py
```
Conferência: o relatório (`docs\relatorio_limpeza.md`) deve mostrar 52 municípios de Rondônia.

## Rotina com duas máquinas
- Ao começar: `git pull`
- Ao terminar: `git add .` → `git commit -m "o que mudou"` → `git push`
- Nunca deixe trabalho sem enviar numa máquina antes de usar a outra.
