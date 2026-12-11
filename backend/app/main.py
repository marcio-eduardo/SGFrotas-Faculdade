from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from backend.app.core.config import settings
from backend.app.core.database import sanitize_db_error
from backend.app.api.v1.api import api_router
from backend.app.services.iot_mqtt_service import iot_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    iot_service.start()
    try:
        yield
    finally:
        iot_service.stop()


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    lifespan=lifespan,
    description="""
    ## 🚀 SGFrotas API - Sistema Integrado de Gestão de Frotas & Operações de Campo
    
    API REST oficial conectada ao **PostgreSQL Exclusivo (SGFrotas)** para gestão operacional da frota, manutenções, multas e abastecimento ValeCard.
    
    ### Principais Recursos Disponibilizados:
    * 🚗 **Torre de Controle:** 4 KPIs em tempo real, listagem filtrada por ATP, máquina de estados da frota e fichas completas.
    * 📱 **Jornada do Técnico (PWA Mobile):** Consulta de veículo cautelado, termo de alocação com trava anti-inativo e devolução com registro de odômetro.
    * ⏱️ **Prazos & Contratos Arval:** Monitoramento de vigência e desmobilização de ativos.
    * 🔧 **Manutenção Preventiva:** Acompanhamento de revisões periódicas a cada 10.000 km e quilometragem restante.
    * 🛡️ **Prevenção de Multa NIC:** Gestão de prazos de indicação de condutor e contagem regressiva para expirar o prazo no DETRAN/órgãos.
    """,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configuração de CORS com suporte a qualquer porta de desenvolvimento local
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Data-Source"],
)

def _cors_headers_from_request(request: Request) -> dict:
    origin = request.headers.get("origin")
    if not origin:
        return {}
    return {
        "Access-Control-Allow-Origin": origin,
        "Access-Control-Allow-Credentials": "true",
        "Access-Control-Allow-Methods": "*",
        "Access-Control-Allow-Headers": "*",
    }


@app.exception_handler(SQLAlchemyError)
async def sqlalchemy_exception_handler(request: Request, exc: SQLAlchemyError):
    return JSONResponse(
        status_code=503,
        content={"detail": f"Banco PostgreSQL (Supabase) indisponível: {sanitize_db_error(exc)}"},
        headers=_cors_headers_from_request(request),
    )


# Handler Global para garantir headers CORS mesmo em caso de erro 500 não tratado
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "Erro interno no servidor SGFrotas.", "error": sanitize_db_error(exc)},
        headers=_cors_headers_from_request(request),
    )

# Registra as rotas da versão 1
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/", tags=["Healthcheck & Status"])
def root():
    """Endpoint raiz para verificação de status da API."""
    return {
        "status": "online",
        "projeto": settings.PROJECT_NAME,
        "versao": settings.VERSION,
        "banco": "PostgreSQL Central (Produção)",
        "documentacao_swagger": "/docs",
        "documentacao_redoc": "/redoc"
    }

@app.get("/health", tags=["Healthcheck & Status"])
def healthcheck():
    """Healthcheck para monitoramento e orquestradores."""
    return {"status": "healthy"}
