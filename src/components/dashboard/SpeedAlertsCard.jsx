import React, { useMemo, useState } from 'react';
import {
  Gauge,
  Thermometer,
  Radar,
  AlertOctagon,
  Terminal,
  ShieldAlert,
  Bell,
  Clock,
  CheckCircle2,
  Send,
} from 'lucide-react';

function getCategoryMeta(item) {
  const cat = String(item?.categoria || '').toUpperCase();
  const tipo = String(item?.tipo_evento || '').toUpperCase();

  if (tipo === 'COMANDO' || cat === 'COMANDO') {
    return {
      label: 'COMANDO',
      icon: Terminal,
      iconColor: 'text-sky-600 dark:text-sky-400',
      badgeClass: 'bg-sky-500/10 text-sky-700 dark:text-sky-300 border border-sky-500/25',
    };
  }
  if (cat === 'EXCESSO_VELOCIDADE') {
    return {
      label: 'EXCESSO VELOCIDADE',
      icon: Gauge,
      iconColor: 'text-rose-600 dark:text-rose-400',
      badgeClass: 'bg-rose-500/10 text-rose-700 dark:text-rose-300 border border-rose-500/25',
    };
  }
  if (cat === 'SUPERAQUECIMENTO') {
    return {
      label: 'SUPERAQUECIMENTO',
      icon: Thermometer,
      iconColor: 'text-amber-600 dark:text-amber-400',
      badgeClass: 'bg-amber-500/10 text-amber-700 dark:text-amber-300 border border-amber-500/25',
    };
  }
  if (cat === 'PROXIMIDADE_CRITICA') {
    return {
      label: 'PROXIMIDADE CRÍTICA',
      icon: Radar,
      iconColor: 'text-light-orange dark:text-fleet-copperGlow',
      badgeClass: 'bg-amber-500/10 text-amber-700 dark:text-amber-300 border border-amber-500/25',
    };
  }
  if (cat === 'COLISAO_IMPACTO') {
    return {
      label: 'COLISÃO / IMPACTO',
      icon: AlertOctagon,
      iconColor: 'text-rose-600 dark:text-rose-400',
      badgeClass: 'bg-alert-vencida text-white border border-rose-500/40',
    };
  }

  return {
    label: cat || 'EVENTO IoT',
    icon: ShieldAlert,
    iconColor: 'text-slate-600 dark:text-slate-300',
    badgeClass: 'fleet-surface-muted text-slate-700 dark:text-slate-300',
  };
}

function getSeverityBadge(severidade, tipoEvento) {
  const sev = String(severidade || '').toUpperCase();
  if (String(tipoEvento || '').toUpperCase() === 'COMANDO') {
    return 'bg-sky-500/10 text-sky-700 dark:text-sky-300 border border-sky-500/25';
  }
  if (sev === 'CRITICA' || sev === 'CRITICAL' || sev === 'ALTA' || sev === 'HIGH') {
    return 'bg-rose-500/10 text-rose-700 dark:text-rose-300 border border-rose-500/25';
  }
  if (sev === 'MEDIA' || sev === 'MEDIUM' || sev === 'ATENCAO' || sev === 'WARNING') {
    return 'bg-amber-500/10 text-amber-700 dark:text-amber-300 border border-amber-500/25';
  }
  return 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 border border-emerald-500/25';
}

function getStatusExecucaoMeta(status) {
  const st = String(status || '').toUpperCase();
  if (st === 'EXECUTADO' || st === 'ACK' || st === 'CONFIRMADO' || st === 'RESOLVIDO') {
    return {
      icon: CheckCircle2,
      className: 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 border border-emerald-500/25',
    };
  }
  if (st === 'ENVIADO' || st === 'PUBLICADO') {
    return {
      icon: Send,
      className: 'bg-sky-500/10 text-sky-700 dark:text-sky-300 border border-sky-500/25',
    };
  }
  return {
    icon: Clock,
    className: 'fleet-surface-muted text-slate-600 dark:text-slate-300',
  };
}

function formatEventDate(value) {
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

export const SpeedAlertsCard = ({
  alertas = [],
  loading = false,
  selectedPlaca = '',
  maxItems = 20,
}) => {
  const [filterMode, setFilterMode] = useState('TODOS');
  const [onlySelectedPlaca, setOnlySelectedPlaca] = useState(false);

  const filteredEvents = useMemo(() => {
    const list = Array.isArray(alertas) ? alertas : [];
    return list
      .filter((item) => {
        if (onlySelectedPlaca && selectedPlaca && item?.placa !== selectedPlaca) {
          return false;
        }
        const tipo = String(item?.tipo_evento || '').toUpperCase();
        if (filterMode === 'ALERTAS') return tipo === 'ALERTA';
        if (filterMode === 'COMANDOS') return tipo === 'COMANDO';
        return true;
      })
      .slice(0, maxItems);
  }, [alertas, filterMode, onlySelectedPlaca, selectedPlaca, maxItems]);

  const counts = useMemo(() => {
    const list = Array.isArray(alertas) ? alertas : [];
    const totalAlertas = list.filter((i) => String(i?.tipo_evento || '').toUpperCase() === 'ALERTA').length;
    const totalComandos = list.filter((i) => String(i?.tipo_evento || '').toUpperCase() === 'COMANDO').length;
    return { total: list.length, totalAlertas, totalComandos };
  }, [alertas]);

  return (
    <div className="fleet-card-surface rounded-2xl p-4 sm:p-5 flex flex-col gap-3.5 h-full">
      {/* Cabeçalho */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div className="flex items-center gap-2.5">
          <div className="p-2 rounded-xl fleet-surface-muted text-light-orange dark:text-fleet-copperGlow">
            <Bell className="w-4 h-4" />
          </div>
          <div>
            <h3 className="text-sm font-extrabold text-slate-900 dark:text-white tracking-tight">
              Alertas IoT & Histórico de Comandos
            </h3>
            <p className="text-[11px] text-slate-500 dark:text-slate-400">
              Eventos críticos de telemetria e auditoria de atuação remota MQTT
            </p>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-1.5">
          {[
            { id: 'TODOS', label: `Todos (${counts.total})` },
            { id: 'ALERTAS', label: `Alertas (${counts.totalAlertas})` },
            { id: 'COMANDOS', label: `Comandos (${counts.totalComandos})` },
          ].map((tab) => {
            const active = filterMode === tab.id;
            return (
              <button
                key={tab.id}
                type="button"
                onClick={() => setFilterMode(tab.id)}
                className={`px-2.5 py-1 rounded-xl text-[11px] font-bold transition-colors ${
                  active
                    ? 'bg-light-orange text-white dark:bg-fleet-copper'
                    : 'fleet-surface-muted text-slate-600 dark:text-slate-300 hover:text-slate-900 dark:hover:text-white'
                }`}
              >
                {tab.label}
              </button>
            );
          })}

          {selectedPlaca && (
            <button
              type="button"
              onClick={() => setOnlySelectedPlaca((prev) => !prev)}
              aria-pressed={onlySelectedPlaca}
              className={`px-2.5 py-1 rounded-xl text-[11px] font-mono font-bold transition-colors border ${
                onlySelectedPlaca
                  ? 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-300 border-emerald-500/35'
                  : 'fleet-surface-muted border-slate-200 dark:border-fleet-titanium/35 text-slate-600 dark:text-slate-300'
              }`}
            >
              {onlySelectedPlaca ? `Placa: ${selectedPlaca}` : 'Todas placas'}
            </button>
          )}
        </div>
      </div>

      {/* Lista de Eventos */}
      <div className="space-y-2.5 max-h-[380px] overflow-y-auto pr-1">
        {loading && filteredEvents.length === 0 ? (
          <div className="py-10 text-center text-xs text-slate-500 dark:text-slate-400">
            Carregando histórico de alertas e comandos...
          </div>
        ) : filteredEvents.length === 0 ? (
          <div className="py-10 rounded-xl fleet-surface-muted text-center space-y-1">
            <div className="text-xs font-bold text-slate-700 dark:text-slate-200">
              Nenhum evento registrado nesta seleção
            </div>
            <div className="text-[11px] text-slate-500 dark:text-slate-400">
              Envie um comando remoto ou simule um alerta crítico para visualizar em tempo real.
            </div>
          </div>
        ) : (
          filteredEvents.map((ev, idx) => {
            const meta = getCategoryMeta(ev);
            const Icon = meta.icon;
            const statusMeta = getStatusExecucaoMeta(ev?.status_execucao);
            const StatusIcon = statusMeta.icon;
            const key = ev?.id_evento ?? ev?.comando_id ?? `${ev?.device_id || 'evt'}-${idx}`;

            return (
              <div
                key={key}
                className="rounded-xl p-3 fleet-surface-muted border border-slate-200/80 dark:border-fleet-titanium/35 flex flex-col gap-2 transition-colors"
              >
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <div className="flex items-center gap-2 min-w-0">
                    <Icon className={`w-4 h-4 shrink-0 ${meta.iconColor}`} />
                    <span className={`px-2 py-0.5 rounded-full text-[10px] font-extrabold ${meta.badgeClass}`}>
                      {meta.label}
                    </span>
                    <span className="font-mono text-[11px] font-black text-slate-800 dark:text-white">
                      {ev?.placa || '—'}
                    </span>
                    <span className="text-[10px] font-mono text-slate-500 dark:text-slate-400 hidden sm:inline">
                      ({ev?.device_id || 'ESP32'})
                    </span>
                  </div>

                  <div className="flex items-center gap-1.5">
                    {ev?.severidade && (
                      <span
                        className={`px-2 py-0.5 rounded-full text-[10px] font-bold uppercase ${getSeverityBadge(
                          ev.severidade,
                          ev.tipo_evento
                        )}`}
                      >
                        {ev.severidade}
                      </span>
                    )}
                    {ev?.status_execucao && (
                      <span
                        className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-bold ${statusMeta.className}`}
                      >
                        <StatusIcon className="w-3 h-3" />
                        {ev.status_execucao}
                      </span>
                    )}
                  </div>
                </div>

                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-1 text-xs">
                  <p className="text-slate-700 dark:text-slate-200 font-medium leading-snug">
                    {ev?.mensagem || 'Evento de telemetria registrado'}
                  </p>
                  <span className="text-[10px] font-mono text-slate-500 dark:text-slate-400 shrink-0">
                    {formatEventDate(ev?.criado_em)}
                  </span>
                </div>
              </div>
            );
          })
        )}
      </div>
    </div>
  );
};

export default SpeedAlertsCard;
