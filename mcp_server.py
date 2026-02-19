import os
import sys
from dotenv import load_dotenv
from rag_utils import RAGUtils
from mcp.server.mcp import FastMCP

load_dotenv()

mcp = FastMCP("servidor de mcp para geriCare")

arquivos_pdf = ["01_posicionamento_institucional.md",
                "02_padrao_de_comunicacao_whatsapp.md",
                "03_beneficios_geriatria.md",
                "04_objecoes_comuns.md",
                "05_fluxo_primeiro_contato.md",
                "06_fluxo_followup.md",
                "07_resgate_pacientes.md",
                "08_boas_praticas_comerciais.md",
                "08_boas_praticas_comerciais.md",]

print('Carrgegando documentos e criando RAGUtils...')
rag_engine = RAGUtils(pdf_paths=arquivos_pdf)
print('RAGUtils criado com sucesso.', file=sys.stderr)

@mcp.tool()
def consultar_documentacao(pergunta:str)->str:
    try:
        contexto = rag_engine.buscar_contexto(pergunta)
        if not contexto:
            return "Desculpe, não encontrei informações relevantes para sua pergunta."
        return contexto
    except Exception as e:
        return f"Erro ao consultar documentação: {str(e)}"

if __name__ == "__main__":
    mcp.run()

