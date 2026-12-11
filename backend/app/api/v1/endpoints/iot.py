import asyncio
import json
import time
from typing import List, Optional

from fastapi import APIRouter, Query, Request, status
from fastapi.responses import StreamingResponse

from backend.app.schemas.iot import (
    AlertaComandoOut,
    ComandoRemotoIn,
    DispositivoIotOut,
    IotStatusOut,
    TelemetriaItemOut,
    TelemetriaPayloadIn,
)
from backend.app.services.iot_mqtt_service import iot_service

router = APIRouter()


@router.get("/status", response_model=IotStatusOut, summary="Status do Barramento MQTT e Frota IoT")
def get_iot_status() -> IotStatusOut:
    """Retorna estado do broker MQTT, modo de persistência e contadores da frota conectada."""
    return iot_service.get_status()


@router.get("/dispositivos", response_model=List[DispositivoIotOut], summary="Dispositivos IoT Embarcados")
def list_dispositivos() -> List[DispositivoIotOut]:
    """Lista os módulos ESP32 cadastrados com estado de conexão e atuadores."""
    return iot_service.list_dispositivos()


@router.get("/telemetria", response_model=List[TelemetriaItemOut], summary="Histórico Recente de Telemetria")
def list_telemetria(
    placa: Optional[str] = Query(None, description="Filtrar leituras por placa do veículo"),
    limit: int = Query(40, ge=1, le=200, description="Quantidade máxima de leituras"),
) -> List[TelemetriaItemOut]:
    """Retorna leituras recentes de telemetria IoT ordenadas da mais nova para a mais antiga."""
    return iot_service.list_telemetria(placa=placa, limit=limit)


@router.post(
    "/telemetria",
    response_model=TelemetriaItemOut,
    status_code=status.HTTP_201_CREATED,
    summary="Ingestão HTTP de Telemetria IoT",
)
def ingest_telemetria(payload: TelemetriaPayloadIn) -> TelemetriaItemOut:
    """Recebe leitura de telemetria (HTTP fallback ou simulador), avalia alertas e publica no stream SSE."""
    return iot_service.ingest_telemetry(payload)


@router.get("/alertas", response_model=List[AlertaComandoOut], summary="Alertas e Comandos Remotos IoT")
def list_alertas(
    limit: int = Query(30, ge=1, le=200, description="Quantidade máxima de eventos"),
) -> List[AlertaComandoOut]:
    """Lista alertas gerados por regras de telemetria e comandos remotos enviados aos veículos."""
    return iot_service.list_alertas(limit=limit)


@router.post(
    "/veiculos/{placa}/comandos",
    response_model=AlertaComandoOut,
    status_code=status.HTTP_201_CREATED,
    summary="Enviar Comando Remoto ao Veículo",
)
def send_comando_remoto(placa: str, payload: ComandoRemotoIn) -> AlertaComandoOut:
    """Registra e publica comando remoto bidirecional via MQTT para o módulo ESP32 do veículo."""
    return iot_service.send_command(placa=placa, cmd=payload)


@router.get("/stream", summary="Stream SSE de Telemetria e Alertas em Tempo Real")
async def stream_iot_events(request: Request) -> StreamingResponse:
    """Server-Sent Events (SSE) em tempo real para telemetria, status, alertas e ACKs."""

    async def event_generator():
        queue = iot_service.subscribe_sse()
        last_keepalive = time.monotonic()
        try:
            initial = iot_service.get_status().model_dump(mode="json")
            yield f"event: connected\ndata: {json.dumps(initial, ensure_ascii=False)}\n\n"
            while True:
                if await request.is_disconnected():
                    break
                try:
                    event = await asyncio.wait_for(queue.get(), timeout=1.0)
                    event_name = event.get("event", "message")
                    data_json = json.dumps(event.get("data", {}), ensure_ascii=False)
                    yield f"event: {event_name}\ndata: {data_json}\n\n"
                    last_keepalive = time.monotonic()
                except asyncio.TimeoutError:
                    if time.monotonic() - last_keepalive >= 15.0:
                        yield ": keepalive\n\n"
                        last_keepalive = time.monotonic()
        except asyncio.CancelledError:
            pass
        finally:
            iot_service.unsubscribe_sse(queue)

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
