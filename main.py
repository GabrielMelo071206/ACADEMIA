from data.model.cliente_model import Cliente
from data.model.plano_model import Plano
from data.repo.cliente_repo import (
    alterar_cliente,
    excluir_cliente,
    inserir_cliente,
    obter_cliente_por_id,
    obter_todos_clientes,
    atualizar_duracao_clientes_diaria
)
from data.repo.plano_repo import (
    alterar_plano,
    excluir_plano,
    inserir_plano,
    obter_plano_por_id,
    obter_todos_planos
)
from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from typing import Optional, List
import uvicorn
from contextlib import asynccontextmanager
from apscheduler.schedulers.background import BackgroundScheduler

scheduler = BackgroundScheduler()

@asynccontextmanager
async def lifespan(app: FastAPI):
    scheduler.add_job(atualizar_duracao_clientes_diaria, 'cron', hour=0, minute=0)
    scheduler.start()
    yield
    scheduler.shutdown()

app = FastAPI(lifespan=lifespan)
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home():
    return RedirectResponse(url="/clientes", status_code=303)

@app.get("/clientes", response_class=HTMLResponse)
async def listar_clientes(request: Request):
    clientes = obter_todos_clientes()
    clientes_com_nome = []
    for c in clientes:
        plano = obter_plano_por_id(c.tipo_plano)
        nome_plano = plano.nome if plano else "Plano não encontrado"
        clientes_com_nome.append({
            "id_cliente": c.id_cliente,
            "nome": c.nome,
            "senha": c.senha,
            "periodo_assinatura": c.periodo_assinatura,
            "ativo": "Sim" if c.ativo else "Não",
            "nome_plano": nome_plano,
        })
    return templates.TemplateResponse("admin/cliente.html", {"request": request, "clientes": clientes_com_nome})

@app.get("/planos", response_class=HTMLResponse)
async def listar_todos_planos(request: Request):
    planos = obter_todos_planos()
    return templates.TemplateResponse("admin/planos.html", {"request": request, "planos": planos})

@app.get("/planos/novo", response_class=HTMLResponse)
async def pagina_cadastro_plano(request: Request):
    return templates.TemplateResponse("admin/cadastro_planos.html", {"request": request})

@app.post("/planos/novo")
async def cadastrar_plano(
    request: Request,
    nome: str = Form(...),
    tipo_plano: str = Form(...),
    preco: str = Form(...),
    duracao: str = Form(...)
):
    try:
        preco_formatado = float(preco.replace(",", "."))
    except ValueError:
        return templates.TemplateResponse(
            "admin/cadastro_planos.html",
            {
                "request": request,
                "erro": "Preço inválido.",
                "nome": nome,
                "tipo_plano": tipo_plano,
                "preco": preco,
                "duracao": duracao
            },
            status_code=400
        )
    novo_plano = Plano(nome=nome, tipo_plano=tipo_plano, preco=preco_formatado, duracao=duracao)
    inserir_plano(novo_plano)
    return RedirectResponse(url="/planos", status_code=303)

@app.get("/clientes/novo", response_class=HTMLResponse)
async def pagina_cadastro_cliente(request: Request):
    planos = obter_todos_planos()
    return templates.TemplateResponse("admin/cadastro_clientes.html", {"request": request, "planos": planos})

@app.post("/clientes/novo")
async def cadastrar_cliente(
    request: Request,
    nome: str = Form(...),
    senha: str = Form(...),
    tipo_plano: int = Form(...),
    periodo_assinatura: int = Form(...),
    ativo: bool = Form(False)
):
    novo_cliente = Cliente(
        nome=nome,
        senha=senha,
        tipo_plano=tipo_plano,
        periodo_assinatura=periodo_assinatura,
        ativo=ativo
    )
    inserir_cliente(novo_cliente)
    return RedirectResponse(url="/clientes", status_code=303)

@app.get("/clientes/editar/{cliente_id}", response_class=HTMLResponse, name="editar_cliente")
async def pagina_editar_cliente(request: Request, cliente_id: int):
    cliente = obter_cliente_por_id(cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    planos = obter_todos_planos()
    return templates.TemplateResponse("admin/editar_clientes.html", {"request": request, "cliente": cliente, "planos": planos})

@app.post("/clientes/editar/{cliente_id}")
async def editar_cliente(
    cliente_id: int,
    nome: str = Form(...),
    senha: str = Form(None),
    tipo_plano: int = Form(...),
    periodo_assinatura: int = Form(...),
    ativo: Optional[str] = Form(None)
):
    cliente_atual = obter_cliente_por_id(cliente_id)
    if not cliente_atual:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    senha_final = senha if senha and senha.strip() else cliente_atual.senha
    ativo_bool = True if ativo == "on" else False
    cliente_atualizado_obj = Cliente(
        id_cliente=cliente_id,
        nome=nome,
        senha=senha_final,
        tipo_plano=tipo_plano,
        periodo_assinatura=periodo_assinatura,
        ativo=ativo_bool
    )
    sucesso = alterar_cliente(cliente_atualizado_obj)
    if not sucesso:
        raise HTTPException(status_code=500, detail="Erro ao atualizar cliente")
    return RedirectResponse(url="/clientes", status_code=303)

@app.get("/planos/editar/{plano_id}")
async def editar_plano(request: Request, plano_id: int):
    plano = obter_plano_por_id(plano_id)
    if not plano:
        raise HTTPException(status_code=404, detail="Plano não encontrado")
    return templates.TemplateResponse("admin/editar_plano.html", {"request": request, "plano": plano})

@app.post("/planos/editar/{plano_id}")
async def editar_plano_post(
    plano_id: int,
    nome: str = Form(...),
    preco: float = Form(...),
    tipo_plano: str = Form(...),
    duracao: int = Form(...)
):
    plano_atualizado = Plano(id_plano=plano_id, nome=nome, tipo_plano=tipo_plano, duracao=duracao, preco=preco)
    sucesso = alterar_plano(plano_atualizado)
    if not sucesso:
        raise HTTPException(status_code=500, detail="Erro ao atualizar plano")
    return RedirectResponse(url="/planos", status_code=303)

@app.get("/clientes/excluir/{cliente_id}", name="excluir_cliente")
async def excluir_cliente_por_id(cliente_id: int):
    sucesso = excluir_cliente(cliente_id)
    if not sucesso:
        raise HTTPException(status_code=500, detail="Erro ao excluir cliente")
    return RedirectResponse(url="/clientes", status_code=303)

@app.get("/planos/excluir/{plano_id}")
async def excluir_plano_por_id(plano_id: int):
    sucesso = excluir_plano(plano_id)
    if not sucesso:
        raise HTTPException(status_code=500, detail="Erro ao excluir plano")
    return RedirectResponse(url="/planos", status_code=303)

@app.get("/api/clientes", response_model=List[dict])
async def api_listar_clientes():
    clientes = obter_todos_clientes()
    return [
        {
            "id_cliente": c.id_cliente,
            "nome": c.nome,
            "senha": c.senha,
            "ativo": c.ativo,
            "tipo_plano": c.tipo_plano,
            "periodo_assinatura": c.periodo_assinatura
        }
        for c in clientes
    ]

@app.get("/api/planos", response_model=List[dict])
async def api_listar_planos():
    return obter_todos_planos()

@app.get("/entrada", response_class=HTMLResponse)
async def entrada_academia():
    with open("templates/cliente/entrada.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    return HTMLResponse(content=html_content)

@app.post("/admin/executar-cobranca")
async def executar_cobranca_manual():
    atualizar_duracao_clientes_diaria()
    return {"message": "Cobrança executada com sucesso"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
