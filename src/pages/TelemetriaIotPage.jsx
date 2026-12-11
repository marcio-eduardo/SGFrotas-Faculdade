import React, { useState, useEffect, useCallback, useMemo, useRef } from 'react';
import { api } from '../services/api';
import { TelemetryMetricsGrid } from '../components/dashboard/TelemetryMetricsGrid';
import { SpeedAlertsCard } from '../components/dashboard/SpeedAlertsCard';
import {
  Radio,
  ArrowLeft,
  Server,
  Database,
  RefreshCw,
  Lock,
  Unlock,
  Volume2,
  VolumeX,
  Activity,
  SlidersHorizontal,
  ChevronDown,
  ChevronUp,
  Send,
  AlertTriangle,
  CheckCircle2,
  Cpu,
  Zap,
  Table2,
  Wifi,
} from 'lucide-react';

const DEFAULT_PLACAS = ['VLC0A01', 'VLC0A02', 'VLC0A03'];

function formatDateTime(value) {
  if (!value) return '—';
  const dt = new Date(value);
  if (Number.isNaN(dt.getTime())) return String(value);
  return dt.toLocaleString('pt-BR', {
    day: '2-digit',
    month: '2-digit',
    hour: '2-digit',
    minute: '2-digit',
    second: '2-digit',
  });
}

function getStorageLabel(mode) {
  if (!mode) return 'Verificando...';
  if (mode === 'postgresql' || mode === 'postgres') return 'PostgreSQL (Persistente)';
  if (mode === 'memory_fallback') return 'Memória Resiliente (Fallback)';
  return mode;
}

export const TelemetriaIotPage = ({ refreshKey = 0, onBackToDashboard }) => {
  const [selectedPlaca, setSelectedPlaca] = useState('VLC0A01');
  const [iotStatus, setIotStatus] = useState(null);
  const [dispositivos, setDispositivos] = useState([]);
  const [telemetria, setTelemetria] = useState([]);
  const [alertas, setAlertas] = useState([]);

  const [loading, setLoading] = useState(true);
  const [apiError, setApiError] = useState(null);
  const [streamMode, setStreamMode] = useState('CONNECTING'); // 'SSE' | 'POLLING' | 'CONNECTING'

  const [commandLoading, setCommandLoading] = useState(null);
  const [commandFeedback, setCommandFeedback] = useState(null);

  const [simulatorOpen, setSimulatorOpen] = useState(false);
  const [simSubmitting, setSimSubmitting] = useState(false);
  const [simFeedback, setSimFeedback] = useState(null);
  const [simPayload, setSimPayload] = useState({
    velocidade_kmh: '62',
    temperatura_c: '34.5',
    umidade_pct: '55',
    distancia_obstaculo_cm: '165',
    bateria_v: '12.6',
    rssi_dbm: '-58',
    impacto_detectado: false,
  });

  const selectedPlacaRef = useRef(selectedPlaca);
  selectedPlacaRef.current = selectedPlaca;

  const carregarSnapshot = useCallback(
    async ({ silent = false } = {}) => {
      if (!silent) setLoading(true);
      try {
        const [statusRes, dispRes, telRes, alertsRes] = await Promise.all([
          api.getIotStatus(),
          api.getIotDispositivos(),
          api.getIotTelemetria(selectedPlacaRef.current, 40),
          api.getIotAlertas(30),
        ]);
        setIotStatus(statusRes || null);
        setDispositivos(Array.isArray(dispRes) ? dispRes : []);
        setTelemetria(Array.isArray(telRes) ? telRes : []);
        setAlertas(Array.isArray(alertsRes) ? alertsRes : []);
        setApiError(null);
      } catch (err) {
        setApiError(err.message || 'Não foi possível conectar aos endpoints IoT.');
      } finally {
        if (!silent) setLoading(false);
      }
    },
    []
  );

  // Carregamento inicial e troca de veículo / refresh global
  useEffect(() => {
    carregarSnapshot();
  }, [selectedPlaca, refreshKey, carregarSnapshot]);

  // Conexão SSE em tempo real com fallback automático para polling de 3s
  useEffect(() => {
    if (typeof EventSource === 'undefined') {
      setStreamMode('POLLING');
      return undefined;
    }

    let closed = false;
    let eventSource = null;

    const handleIncomingEvent = (rawEvent, forcedType = null) => {
      if (closed) return;
      try {
        const parsed = JSON.parse(rawEvent.data);
        const eventType = forcedType || parsed?.type || parsed?.event || '';
        const data = parsed?.data && typeof parsed.data === 'object' ? parsed.data : parsed;

        if (eventType === 'telemetria' && data) {
          if (data.placa === selectedPlacaRef.current) {
            setTelemetria((prev) => {
              const exists = data.id_telemetria && prev.some((p) => p.id_telemetria === data.id_telemetria);
              if (exists) return prev;
              return [data, ...prev].slice(0, 40);
            });
          }
          carregarSnapshot({ silent: true });
        } else if (eventType === 'alerta' || eventType === 'comando') {
          if (data && (data.id_evento || data.mensagem)) {
            setAlertas((prev) => {
              const exists = data.id_evento && prev.some((p) => p.id_evento === data.id_evento);
              if (exists) return prev;
              return [data, ...prev].slice(0, 30);
            });
          }
          carregarSnapshot({ silent: true });
        } else if (eventType === 'status' && data) {
          setIotStatus((prev) => ({ ...(prev || {}), ...data }));
        } else {
          carregarSnapshot({ silent: true });
        }
      } catch {
        // Ignora frames keep-alive ou não JSON
      }
    };

    try {
      setStreamMode('CONNECTING');
      eventSource = new EventSource(api.getIotStreamUrl());

      eventSource.onopen = () => {
        if (!closed) setStreamMode('SSE');
      };

      eventSource.onmessage = (ev) => handleIncomingEvent(ev);
      eventSource.addEventListener('telemetria', (ev) => handleIncomingEvent(ev, 'telemetria'));
      eventSource.addEventListener('alerta', (ev) => handleIncomingEvent(ev, 'alerta'));
      eventSource.addEventListener('comando', (ev) => handleIncomingEvent(ev, 'comando'));
      eventSource.addEventListener('dispositivo', () => carregarSnapshot({ silent: true }));
      eventSource.addEventListener('status', (ev) => handleIncomingEvent(ev, 'status'));

      eventSource.onerror = () => {
        if (closed) return;
        setStreamMode('POLLING');
        eventSource?.close();
      };
    } catch {
      setStreamMode('POLLING');
    }

    return () => {
      closed = true;
      eventSource?.close();
    };
  }, [carregarSnapshot]);

  // Fallback automático: polling a cada 3s quando SSE não estiver ativo
  useEffect(() => {
    if (streamMode !== 'POLLING') return undefined;
    const timer = setInterval(() => {
      carregarSnapshot({ silent: true });
    }, 3000);
    return () => clearInterval(timer);
  }, [streamMode, carregarSnapshot]);

  // Lista unificada de veículos/dispositivos (garantindo VLC0A01, VLC0A02, VLC0A03)
  const vehicleOptions = useMemo(() => {
    const byPlaca = new Map();
    DEFAULT_PLACAS.forEach((placa, idx) => {
      byPlaca.set(placa, {
        placa,
        device_id: `ESP32-KWID-0${idx + 1}`,
        status_conexao: 'offline',
        ignicao_bloqueada: false,
        buzzer_ativo: false,
      });
    });
    dispositivos.forEach((d) => {
      if (d?.placa) {
        byPlaca.set(d.placa, d);
      }
    });
    return Array.from(byPlaca.values());
  }, [dispositivos]);

  const currentDevice = useMemo(
    () => vehicleOptions.find((d) => d.placa === selectedPlaca) || null,
    [vehicleOptions, selectedPlaca]
  );

  const orderedFramesDesc = useMemo(() => {
    return [...telemetria].sort((a, b) => {
      const ta = a?.recebido_em ? new Date(a.recebido_em).getTime() : Number(a?.id_telemetria || 0);
      const tb = b?.recebido_em ? new Date(b.recebido_em).getTime() : Number(b?.id_telemetria || 0);
      return tb - ta;
    });
  }, [telemetria]);

  const handleSendCommand = async (acao, label) => {
    setCommandLoading(acao);
    setCommandFeedback(null);
    try {
      const res = await api.sendIotCommand(selectedPlaca, acao, 'DASHBOARD_GESTOR');
      setCommandFeedback({
        type: 'success',
        text: `Comando "${label}" enviado para ${selectedPlaca}${
          res?.comando_id ? ` (ID: ${res.comando_id})` : ''
        }.`,
      });
      await carregarSnapshot({ silent: true });
    } catch (err) {
      setCommandFeedback({
        type: 'error',
        text: `Falha ao enviar "${label}" para ${selectedPlaca}: ${err.message}`,
      });
    } finally {
      setCommandLoading(null);
    }
  };

  const applyPresetAndOptionallySend = async (presetType, sendImmediately = false) => {
    const nextPayload =
      presetType === 'CRITICO'
        ? {
            velocidade_kmh: '118',
            temperatura_c: '96.5',
            umidade_pct: '32',
            distancia_obstaculo_cm: '18',
            bateria_v: '11.2',
            rssi_dbm: '-76',
            impacto_detectado: true,
          }
        : {
            velocidade_kmh: '58',
            temperatura_c: '32.0',
            umidade_pct: '56',
            distancia_obstaculo_cm: '185',
            bateria_v: '12.7',
            rssi_dbm: '-56',
            impacto_detectado: false,
          };

    setSimPayload(nextPayload);
    if (sendImmediately) {
      await submitTelemetrySample(nextPayload);
    }
  };

  const submitTelemetrySample = async (payloadOverride = null) => {
    const source = payloadOverride || simPayload;
    setSimSubmitting(true);
    setSimFeedback(null);
    try {
      const body = {
        device_id: currentDevice?.device_id || `ESP32-${selectedPlaca}`,
        placa: selectedPlaca,
        velocidade_kmh: Number(source.velocidade_kmh) || 0,
        temperatura_c: Number(source.temperatura_c) || 0,
        umidade_pct: Number(source.umidade_pct) || 0,
        distancia_obstaculo_cm: Number(source.distancia_obstaculo_cm) || 0,
        bateria_v: Number(source.bateria_v) || 12.5,
        impacto_detectado: Boolean(source.impacto_detectado),
        ignicao_bloqueada: Boolean(currentDevice?.ignicao_bloqueada),
        buzzer_ativo: Boolean(currentDevice?.buzzer_ativo),
        rssi_dbm: Number(source.rssi_dbm) || -60,
        delta_km: 0.25,
        uptime_s: Math.floor((Date.now() / 1000) % 86400),
      };

      await api.postIotTelemetria(body);
      setSimFeedback({
        type: 'success',
        text: `Frame de telemetria injetado para ${selectedPlaca} (${body.velocidade_kmh} km/h, ${body.temperatura_c} °C).`,
      });
      await carregarSnapshot({ silent: true });
    } catch (err) {
      setSimFeedback({
        type: 'error',
        text: `Erro ao injetar telemetria: ${err.message}`,
      });
    } finally {
      setSimSubmitting(false);
    }
  };

  const mqttConnected = Boolean(iotStatus?.mqtt_connected);
  const storageMode = iotStatus?.storage_mode || 'memory_fallback';
  const isMemoryFallback = storageMode === 'memory_fallback';
  const deviceOnline = String(currentDevice?.status_conexao || '').toLowerCase() === 'online';

  return (
    <div className="space-y-5 animate-fadeUp pb-10">
      {/* Cabeçalho Principal IoT */}
      <div className="fleet-card-surface rounded-2xl p-4 sm:p-5 space-y-4">
        <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div className="space-y-1.5">
            <div className="flex items-center gap-2 text-xs font-semibold text-slate-500 dark:text-slate-400">
              {onBackToDashboard && (
                <>
                  <button
                    type="button"
                    onClick={onBackToDashboard}
                    className="inline-flex items-center gap-1 hover:text-light-orange dark:hover:text-fleet-copperGlow transition-colors"
                  >
                    <ArrowLeft className="w-3.5 h-3.5" />
                    <span>Dashboard</span>
                  </button>
                  <span>/</span>
                </>
              )}
              <span className="text-light-orange dark:text-fleet-copperGlow font-bold inline-flex items-center gap-1">
                <Radio className="w-3.5 h-3.5" />
                Telemetria IoT em Tempo Real
              </span>
            </div>

            <div className="flex flex-wrap items-center gap-2.5">
              <h1 className="text-xl sm:text-2xl font-black tracking-tight text-slate-900 dark:text-white">
                Central IoT — ESP32 & Barramento MQTT
              </h1>
              <span
                className={`inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[11px] font-bold border ${
                  streamMode === 'SSE'
                    ? 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border-emerald-500/30'
                    : streamMode === 'POLLING'
                    ? 'bg-amber-500/10 text-amber-700 dark:text-amber-400 border-amber-500/30'
                    : 'fleet-surface-muted text-slate-600 dark:text-slate-300'
                }`}
              >
                <span
                  className={`w-2 h-2 rounded-full ${
                    streamMode === 'SSE'
                      ? 'bg-emerald-500 animate-pulse'
                      : streamMode === 'POLLING'
                      ? 'bg-amber-500'
                      : 'bg-slate-400'
                  }`}
                />
                {streamMode === 'SSE'
                  ? 'SSE Tempo Real Ativo'
                  : streamMode === 'POLLING'
                  ? 'Fallback Polling 3s'
                  : 'Conectando Stream...'}
              </span>
            </div>
          </div>

          {/* Seletor de Veículo/Dispositivo + Botão Atualizar */}
          <div className="flex flex-wrap items-center gap-2">
            <div className="flex items-center gap-1 p-1 rounded-xl fleet-surface-muted">
              {vehicleOptions.map((item) => {
                const isSelected = item.placa === selectedPlaca;
                const isOnline = String(item.status_conexao || '').toLowerCase() === 'online';
                return (
                  <button
                    key={item.placa}
                    type="button"
                    onClick={() => setSelectedPlaca(item.placa)}
                    className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-mono font-bold transition-all ${
                      isSelected
                        ? 'bg-light-orange text-white dark:bg-fleet-copper shadow-sm'
                        : 'text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white'
                    }`}
                  >
                    <span
                      className={`w-2 h-2 rounded-full ${
                        isOnline ? 'bg-emerald-400' : isSelected ? 'bg-white/60' : 'bg-slate-400'
                      }`}
                    />
                    <span>{item.placa}</span>
                  </button>
                );
              })}
            </div>

            <button
              type="button"
              onClick={() => carregarSnapshot()}
              disabled={loading}
              className="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl text-xs font-bold fleet-surface-muted text-slate-700 dark:text-slate-200 hover:text-slate-900 dark:hover:text-white transition-colors disabled:opacity-60"
            >
              <RefreshCw className={`w-3.5 h-3.5 ${loading ? 'animate-spin' : ''}`} />
              <span>Atualizar</span>
            </button>
          </div>
        </div>

        {/* Barra de Metadados de Infraestrutura MQTT & Armazenamento */}
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5 pt-3 border-t border-slate-200/80 dark:border-fleet-titanium/35">
          <div className="rounded-xl p-2.5 fleet-surface-muted flex items-center justify-between gap-2">
            <div className="flex items-center gap-2 min-w-0">
              <Server className="w-4 h-4 text-sky-600 dark:text-sky-400 shrink-0" />
              <div className="min-w-0">
                <div className="text-[10px] font-bold uppercase text-slate-500 dark:text-slate-400">Broker MQTT</div>
                <div className="text-xs font-mono font-bold text-slate-800 dark:text-slate-100 truncate">
                  {iotStatus ? `${iotStatus.broker_host}:${iotStatus.broker_port}` : 'broker.hivemq.com:1883'}
                </div>
              </div>
            </div>
            <span
              className={`px-2 py-0.5 rounded-full text-[10px] font-extrabold shrink-0 ${
                mqttConnected
                  ? 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border border-emerald-500/25'
                  : 'bg-rose-500/10 text-rose-700 dark:text-rose-400 border border-rose-500/25'
              }`}
            >
              {mqttConnected ? 'Conectado' : 'Desconectado'}
            </span>
          </div>

          <div className="rounded-xl p-2.5 fleet-surface-muted flex items-center justify-between gap-2">
            <div className="flex items-center gap-2 min-w-0">
              <Database className="w-4 h-4 text-light-orange dark:text-fleet-copperGlow shrink-0" />
              <div className="min-w-0">
                <div className="text-[10px] font-bold uppercase text-slate-500 dark:text-slate-400">Persistência</div>
                <div className="text-xs font-bold text-slate-800 dark:text-slate-100 truncate">
                  {getStorageLabel(storageMode)}
                </div>
              </div>
            </div>
            <span
              className={`px-2 py-0.5 rounded-full text-[10px] font-extrabold shrink-0 ${
                isMemoryFallback
                  ? 'bg-amber-500/10 text-amber-700 dark:text-amber-400 border border-amber-500/25'
                  : 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border border-emerald-500/25'
              }`}
            >
              {isMemoryFallback ? 'Fallback' : 'PGSQL'}
            </span>
          </div>

          <div className="rounded-xl p-2.5 fleet-surface-muted flex items-center gap-2 min-w-0">
            <Radio className="w-4 h-4 text-emerald-600 dark:text-emerald-400 shrink-0" />
            <div className="min-w-0">
              <div className="text-[10px] font-bold uppercase text-slate-500 dark:text-slate-400">Prefixo Tópico</div>
              <div className="text-xs font-mono font-bold text-slate-800 dark:text-slate-100 truncate">
                {iotStatus?.topic_prefix || 'sgfrotas/iot'}
              </div>
            </div>
          </div>

          <div className="rounded-xl p-2.5 fleet-surface-muted flex items-center justify-between gap-2">
            <div className="flex items-center gap-2 min-w-0">
              <Cpu className="w-4 h-4 text-slate-600 dark:text-slate-300 shrink-0" />
              <div className="min-w-0">
                <div className="text-[10px] font-bold uppercase text-slate-500 dark:text-slate-400">Dispositivos / Alertas</div>
                <div className="text-xs font-mono font-bold text-slate-800 dark:text-slate-100">
                  {iotStatus?.dispositivos_online ?? 0}/{iotStatus?.total_dispositivos ?? vehicleOptions.length} online
                </div>
              </div>
            </div>
            <span className="px-2 py-0.5 rounded-full text-[10px] font-extrabold bg-rose-500/10 text-rose-700 dark:text-rose-400 border border-rose-500/25 shrink-0">
              {iotStatus?.alertas_ativos ?? 0} alertas
            </span>
          </div>
        </div>
      </div>

      {apiError && (
        <div
          role="alert"
          className="rounded-2xl p-4 bg-rose-500/10 border border-rose-500/30 text-rose-700 dark:text-rose-300 flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs"
        >
          <div className="flex items-start gap-2.5">
            <AlertTriangle className="w-4 h-4 shrink-0 mt-0.5 text-rose-600 dark:text-rose-400" />
            <div>
              <strong className="font-bold block">Erro ao consultar camada IoT</strong>
              <span>{apiError}</span>
            </div>
          </div>
          <button
            type="button"
            onClick={() => carregarSnapshot()}
            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-rose-600 hover:bg-rose-500 text-white font-bold shrink-0 self-start sm:self-auto"
          >
            <RefreshCw className="w-3.5 h-3.5" />
            <span>Reconectar</span>
          </button>
        </div>
      )}

      {/* KPIs e Sparklines de Telemetria ao Vivo */}
      <TelemetryMetricsGrid telemetria={telemetria} dispositivo={currentDevice} loading={loading} />

      {/* Painel de Controle Bidirecional + Simulador Rápido */}
      <div className="grid grid-cols-1 xl:grid-cols-12 gap-4 items-start">
        {/* Controle Bidirecional (Atuadores Remotos) */}
        <div className="xl:col-span-5 space-y-4">
          <div className="fleet-card-surface rounded-2xl p-4 sm:p-5 space-y-4">
            <div className="flex items-start justify-between gap-3">
              <div className="flex items-center gap-2.5">
                <div className="p-2 rounded-xl fleet-surface-muted text-light-orange dark:text-fleet-copperGlow">
                  <Zap className="w-4 h-4" />
                </div>
                <div>
                  <h2 className="text-sm font-extrabold text-slate-900 dark:text-white">
                    Painel de Controle Bidirecional
                  </h2>
                  <p className="text-[11px] text-slate-500 dark:text-slate-400">
                    Atuadores remotos ESP32 via tópico MQTT de comando
                  </p>
                </div>
              </div>

              <span
                className={`inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-[10px] font-bold border ${
                  deviceOnline
                    ? 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border-emerald-500/25'
                    : 'fleet-surface-muted text-slate-600 dark:text-slate-300'
                }`}
              >
                <Wifi className="w-3 h-3" />
                {deviceOnline ? 'Online' : 'Offline / Standby'}
              </span>
            </div>

            <div className="rounded-xl p-3 fleet-surface-muted flex flex-wrap items-center justify-between gap-2 text-[11px]">
              <div>
                <span className="text-slate-500 dark:text-slate-400">Dispositivo: </span>
                <strong className="font-mono text-slate-800 dark:text-white">
                  {currentDevice?.device_id || `ESP32-${selectedPlaca}`}
                </strong>
              </div>
              <div>
                <span className="text-slate-500 dark:text-slate-400">Último heartbeat: </span>
                <strong className="font-mono text-slate-800 dark:text-white">
                  {formatDateTime(currentDevice?.ultimo_heartbeat)}
                </strong>
              </div>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
              <button
                type="button"
                disabled={commandLoading !== null}
                onClick={() => handleSendCommand('BLOQUEAR_IGNICAO', 'Bloquear Ignição')}
                className="inline-flex items-center justify-center gap-2 px-3.5 py-2.5 rounded-xl text-xs font-bold bg-rose-600 hover:bg-rose-500 text-white transition-colors disabled:opacity-60"
              >
                <Lock className="w-4 h-4" />
                <span>{commandLoading === 'BLOQUEAR_IGNICAO' ? 'Enviando...' : 'Bloquear Ignição'}</span>
              </button>

              <button
                type="button"
                disabled={commandLoading !== null}
                onClick={() => handleSendCommand('LIBERAR_IGNICAO', 'Liberar Ignição')}
                className="inline-flex items-center justify-center gap-2 px-3.5 py-2.5 rounded-xl text-xs font-bold bg-emerald-600 hover:bg-emerald-500 text-white transition-colors disabled:opacity-60"
              >
                <Unlock className="w-4 h-4" />
                <span>{commandLoading === 'LIBERAR_IGNICAO' ? 'Enviando...' : 'Liberar Ignição'}</span>
              </button>

              <button
                type="button"
                disabled={commandLoading !== null}
                onClick={() => handleSendCommand('ATIVAR_BUZZER', 'Ativar Buzzer')}
                className="inline-flex items-center justify-center gap-2 px-3.5 py-2.5 rounded-xl text-xs font-bold bg-light-orange hover:bg-light-orangeHover dark:bg-fleet-copper dark:hover:bg-fleet-copperGlow text-white transition-colors disabled:opacity-60"
              >
                <Volume2 className="w-4 h-4" />
                <span>{commandLoading === 'ATIVAR_BUZZER' ? 'Enviando...' : 'Ativar Buzzer'}</span>
              </button>

              <button
                type="button"
                disabled={commandLoading !== null}
                onClick={() => handleSendCommand('DESATIVAR_BUZZER', 'Desativar Buzzer')}
                className="inline-flex items-center justify-center gap-2 px-3.5 py-2.5 rounded-xl text-xs font-bold fleet-surface-muted border border-slate-200 dark:border-fleet-titanium/45 text-slate-800 dark:text-slate-100 hover:bg-slate-200/70 dark:hover:bg-fleet-graphite transition-colors disabled:opacity-60"
              >
                <VolumeX className="w-4 h-4" />
                <span>{commandLoading === 'DESATIVAR_BUZZER' ? 'Enviando...' : 'Desativar Buzzer'}</span>
              </button>
            </div>

            <button
              type="button"
              disabled={commandLoading !== null}
              onClick={() => handleSendCommand('PING', 'Ping ESP32')}
              className="w-full inline-flex items-center justify-center gap-2 px-3.5 py-2 rounded-xl text-xs font-bold border border-sky-500/35 bg-sky-500/10 text-sky-700 dark:text-sky-300 hover:bg-sky-500/20 transition-colors disabled:opacity-60"
            >
              <Activity className="w-4 h-4" />
              <span>{commandLoading === 'PING' ? 'Enviando Ping...' : 'Ping ESP32 (Verificar Conectividade)'}</span>
            </button>

            {commandFeedback && (
              <div
                role="status"
                className={`rounded-xl p-3 text-xs font-semibold flex items-start gap-2 border ${
                  commandFeedback.type === 'success'
                    ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-700 dark:text-emerald-300'
                    : 'bg-rose-500/10 border-rose-500/30 text-rose-700 dark:text-rose-300'
                }`}
              >
                {commandFeedback.type === 'success' ? (
                  <CheckCircle2 className="w-4 h-4 shrink-0 mt-0.5" />
                ) : (
                  <AlertTriangle className="w-4 h-4 shrink-0 mt-0.5" />
                )}
                <span>{commandFeedback.text}</span>
              </div>
            )}
          </div>

          {/* Simulador Rápido / Teste em Tela (Colapsável) */}
          <div className="fleet-card-surface rounded-2xl overflow-hidden">
            <button
              type="button"
              aria-expanded={simulatorOpen}
              onClick={() => setSimulatorOpen((prev) => !prev)}
              className="w-full p-4 flex items-center justify-between gap-3 text-left hover:bg-slate-50/60 dark:hover:bg-fleet-graphite/40 transition-colors"
            >
              <div className="flex items-center gap-2.5">
                <div className="p-2 rounded-xl fleet-surface-muted text-amber-600 dark:text-amber-400">
                  <SlidersHorizontal className="w-4 h-4" />
                </div>
                <div>
                  <div className="text-sm font-extrabold text-slate-900 dark:text-white">
                    Simulador Rápido / Teste em Tela
                  </div>
                  <div className="text-[11px] text-slate-500 dark:text-slate-400">
                    Injete pacotes POST /iot/telemetria e valide alertas na hora
                  </div>
                </div>
              </div>
              {simulatorOpen ? (
                <ChevronUp className="w-4 h-4 text-slate-500" />
              ) : (
                <ChevronDown className="w-4 h-4 text-slate-500" />
              )}
            </button>

            {simulatorOpen && (
              <div className="px-4 pb-4 pt-2 border-t border-slate-200/80 dark:border-fleet-titanium/35 space-y-3">
                <div className="flex flex-wrap gap-2">
                  <button
                    type="button"
                    disabled={simSubmitting}
                    onClick={() => applyPresetAndOptionallySend('NORMAL', false)}
                    className="px-2.5 py-1.5 rounded-xl text-[11px] font-bold fleet-surface-muted text-slate-700 dark:text-slate-200 hover:text-slate-900 dark:hover:text-white"
                  >
                    Preset Normal
                  </button>
                  <button
                    type="button"
                    disabled={simSubmitting}
                    onClick={() => applyPresetAndOptionallySend('CRITICO', true)}
                    className="px-2.5 py-1.5 rounded-xl text-[11px] font-bold bg-rose-600 hover:bg-rose-500 text-white transition-colors disabled:opacity-60"
                  >
                    Simular Alerta Crítico
                  </button>
                </div>

                <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5">
                  <label className="space-y-1 text-[11px] font-semibold text-slate-600 dark:text-slate-300">
                    <span>Velocidade (km/h)</span>
                    <input
                      type="number"
                      min="0"
                      step="1"
                      value={simPayload.velocidade_kmh}
                      onChange={(e) => setSimPayload((p) => ({ ...p, velocidade_kmh: e.target.value }))}
                      className="w-full px-2.5 py-1.5 rounded-lg fleet-surface-muted text-xs font-mono text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-light-orange dark:focus:ring-fleet-copper"
                    />
                  </label>

                  <label className="space-y-1 text-[11px] font-semibold text-slate-600 dark:text-slate-300">
                    <span>Temp (°C)</span>
                    <input
                      type="number"
                      step="0.5"
                      value={simPayload.temperatura_c}
                      onChange={(e) => setSimPayload((p) => ({ ...p, temperatura_c: e.target.value }))}
                      className="w-full px-2.5 py-1.5 rounded-lg fleet-surface-muted text-xs font-mono text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-light-orange dark:focus:ring-fleet-copper"
                    />
                  </label>

                  <label className="space-y-1 text-[11px] font-semibold text-slate-600 dark:text-slate-300">
                    <span>Umidade (%)</span>
                    <input
                      type="number"
                      min="0"
                      max="100"
                      value={simPayload.umidade_pct}
                      onChange={(e) => setSimPayload((p) => ({ ...p, umidade_pct: e.target.value }))}
                      className="w-full px-2.5 py-1.5 rounded-lg fleet-surface-muted text-xs font-mono text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-light-orange dark:focus:ring-fleet-copper"
                    />
                  </label>

                  <label className="space-y-1 text-[11px] font-semibold text-slate-600 dark:text-slate-300">
                    <span>Obstáculo (cm)</span>
                    <input
                      type="number"
                      min="0"
                      value={simPayload.distancia_obstaculo_cm}
                      onChange={(e) => setSimPayload((p) => ({ ...p, distancia_obstaculo_cm: e.target.value }))}
                      className="w-full px-2.5 py-1.5 rounded-lg fleet-surface-muted text-xs font-mono text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-light-orange dark:focus:ring-fleet-copper"
                    />
                  </label>

                  <label className="space-y-1 text-[11px] font-semibold text-slate-600 dark:text-slate-300">
                    <span>Bateria (V)</span>
                    <input
                      type="number"
                      min="0"
                      step="0.1"
                      value={simPayload.bateria_v}
                      onChange={(e) => setSimPayload((p) => ({ ...p, bateria_v: e.target.value }))}
                      className="w-full px-2.5 py-1.5 rounded-lg fleet-surface-muted text-xs font-mono text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-light-orange dark:focus:ring-fleet-copper"
                    />
                  </label>

                  <label className="space-y-1 text-[11px] font-semibold text-slate-600 dark:text-slate-300">
                    <span>RSSI (dBm)</span>
                    <input
                      type="number"
                      value={simPayload.rssi_dbm}
                      onChange={(e) => setSimPayload((p) => ({ ...p, rssi_dbm: e.target.value }))}
                      className="w-full px-2.5 py-1.5 rounded-lg fleet-surface-muted text-xs font-mono text-slate-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-light-orange dark:focus:ring-fleet-copper"
                    />
                  </label>
                </div>

                <div className="flex flex-wrap items-center justify-between gap-2 pt-1">
                  <label className="inline-flex items-center gap-2 text-xs font-semibold text-slate-700 dark:text-slate-200 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={simPayload.impacto_detectado}
                      onChange={(e) => setSimPayload((p) => ({ ...p, impacto_detectado: e.target.checked }))}
                      className="rounded border-slate-300 dark:border-fleet-titanium text-rose-600 focus:ring-rose-500"
                    />
                    <span>Impacto / Colisão detectada</span>
                  </label>

                  <button
                    type="button"
                    disabled={simSubmitting}
                    onClick={() => submitTelemetrySample()}
                    className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-bold bg-light-orange hover:bg-light-orangeHover dark:bg-fleet-copper dark:hover:bg-fleet-copperGlow text-white transition-colors disabled:opacity-60"
                  >
                    <Send className="w-3.5 h-3.5" />
                    <span>{simSubmitting ? 'Injetando...' : `Enviar para ${selectedPlaca}`}</span>
                  </button>
                </div>

                {simFeedback && (
                  <div
                    role="status"
                    className={`rounded-xl p-2.5 text-xs font-semibold border ${
                      simFeedback.type === 'success'
                        ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-700 dark:text-emerald-300'
                        : 'bg-rose-500/10 border-rose-500/30 text-rose-700 dark:text-rose-300'
                    }`}
                  >
                    {simFeedback.text}
                  </div>
                )}
              </div>
            )}
          </div>
        </div>

        {/* Histórico de Alertas & Comandos */}
        <div className="xl:col-span-7">
          <SpeedAlertsCard alertas={alertas} loading={loading} selectedPlaca={selectedPlaca} maxItems={25} />
        </div>
      </div>

      {/* Tabela de Leituras Recentes */}
      <div className="fleet-card-surface rounded-2xl p-4 sm:p-5 space-y-3.5">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div className="flex items-center gap-2.5">
            <div className="p-2 rounded-xl fleet-surface-muted text-sky-600 dark:text-sky-400">
              <Table2 className="w-4 h-4" />
            </div>
            <div>
              <h2 className="text-sm font-extrabold text-slate-900 dark:text-white">
                Leituras Recentes de Telemetria ({selectedPlaca})
              </h2>
              <p className="text-[11px] text-slate-500 dark:text-slate-400">
                Últimos {orderedFramesDesc.length} pacotes recebidos via MQTT / HTTP
              </p>
            </div>
          </div>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left border-collapse text-xs">
            <thead>
              <tr className="border-b border-slate-200 dark:border-fleet-titanium/40 text-[10px] font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
                <th className="py-2.5 px-3">Recebido em</th>
                <th className="py-2.5 px-3">Dispositivo</th>
                <th className="py-2.5 px-3">Velocidade</th>
                <th className="py-2.5 px-3">Temp / Umid</th>
                <th className="py-2.5 px-3">Distância</th>
                <th className="py-2.5 px-3">Bateria / RSSI</th>
                <th className="py-2.5 px-3">Estado</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-100 dark:divide-fleet-titanium/25">
              {orderedFramesDesc.length === 0 ? (
                <tr>
                  <td colSpan={7} className="py-8 text-center text-xs text-slate-500 dark:text-slate-400">
                    Nenhuma leitura registrada para {selectedPlaca}. Abra o Simulador Rápido ou ligue o ESP32 no Wokwi.
                  </td>
                </tr>
              ) : (
                orderedFramesDesc.slice(0, 20).map((row, idx) => {
                  const speedHigh = Number(row.velocidade_kmh) > 80;
                  const tempHigh = Number(row.temperatura_c) >= 85;
                  const distNear =
                    row.distancia_obstaculo_cm !== null &&
                    row.distancia_obstaculo_cm !== undefined &&
                    Number(row.distancia_obstaculo_cm) <= 30;
                  const isAlertRow = Boolean(row.impacto_detectado) || speedHigh || tempHigh || distNear;

                  return (
                    <tr
                      key={row.id_telemetria ?? `${row.device_id}-${idx}`}
                      className="hover:bg-slate-50/80 dark:hover:bg-fleet-graphite/40 transition-colors"
                    >
                      <td className="py-2.5 px-3 font-mono text-[11px] text-slate-600 dark:text-slate-300 whitespace-nowrap">
                        {formatDateTime(row.recebido_em)}
                      </td>
                      <td className="py-2.5 px-3 whitespace-nowrap">
                        <div className="font-mono font-bold text-slate-900 dark:text-white">{row.placa}</div>
                        <div className="text-[10px] font-mono text-slate-500 dark:text-slate-400">{row.device_id}</div>
                      </td>
                      <td className="py-2.5 px-3 font-mono font-bold whitespace-nowrap">
                        <span className={speedHigh ? 'text-rose-600 dark:text-rose-400' : 'text-slate-800 dark:text-slate-100'}>
                          {Number(row.velocidade_kmh).toFixed(1)} km/h
                        </span>
                      </td>
                      <td className="py-2.5 px-3 font-mono whitespace-nowrap">
                        <span className={tempHigh ? 'font-bold text-rose-600 dark:text-rose-400' : 'text-slate-800 dark:text-slate-100'}>
                          {Number(row.temperatura_c).toFixed(1)} °C
                        </span>
                        {row.umidade_pct !== null && row.umidade_pct !== undefined && (
                          <span className="text-slate-500 dark:text-slate-400 ml-1.5">
                            ({Number(row.umidade_pct).toFixed(0)}%)
                          </span>
                        )}
                      </td>
                      <td className="py-2.5 px-3 font-mono whitespace-nowrap">
                        <span className={distNear ? 'font-bold text-rose-600 dark:text-rose-400' : 'text-slate-800 dark:text-slate-100'}>
                          {row.distancia_obstaculo_cm !== null && row.distancia_obstaculo_cm !== undefined
                            ? `${Number(row.distancia_obstaculo_cm).toFixed(0)} cm`
                            : '—'}
                        </span>
                      </td>
                      <td className="py-2.5 px-3 font-mono text-[11px] text-slate-700 dark:text-slate-300 whitespace-nowrap">
                        <span>
                          {row.bateria_v !== null && row.bateria_v !== undefined
                            ? `${Number(row.bateria_v).toFixed(2)}V`
                            : '—'}
                        </span>
                        <span className="mx-1 text-slate-400">•</span>
                        <span>{row.rssi_dbm !== null && row.rssi_dbm !== undefined ? `${row.rssi_dbm} dBm` : '—'}</span>
                      </td>
                      <td className="py-2.5 px-3 whitespace-nowrap">
                        <div className="flex flex-wrap items-center gap-1">
                          {row.impacto_detectado ? (
                            <span className="px-2 py-0.5 rounded-full text-[10px] font-black bg-alert-vencida text-white">
                              IMPACTO
                            </span>
                          ) : isAlertRow ? (
                            <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-amber-500/10 text-amber-700 dark:text-amber-400 border border-amber-500/25">
                              ALERTA
                            </span>
                          ) : (
                            <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border border-emerald-500/25">
                              NORMAL
                            </span>
                          )}
                          {row.ignicao_bloqueada && (
                            <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-rose-500/10 text-rose-700 dark:text-rose-400 border border-rose-500/25">
                              BLOQ
                            </span>
                          )}
                          {row.buzzer_ativo && (
                            <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-amber-500/10 text-amber-700 dark:text-amber-400 border border-amber-500/25">
                              BUZZER
                            </span>
                          )}
                        </div>
                      </td>
                    </tr>
                  );
                })
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

export default TelemetriaIotPage;
