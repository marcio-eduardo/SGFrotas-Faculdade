import React, { useMemo } from 'react';
import {
  Gauge,
  Thermometer,
  Radar,
  BatteryCharging,
  Wifi,
  ShieldAlert,
  Lock,
  Unlock,
  Volume2,
  VolumeX,
  Droplets,
  Activity,
} from 'lucide-react';

function buildSparklinePoints(values, width = 220, height = 52, padding = 4) {
  if (!Array.isArray(values) || values.length === 0) return { points: '', lastPoint: null, min: 0, max: 0 };

  const numeric = values.map((v) => Number(v)).filter((v) => Number.isFinite(v));
  if (numeric.length === 0) return { points: '', lastPoint: null, min: 0, max: 0 };

  const min = Math.min(...numeric);
  const max = Math.max(...numeric);
  const range = max - min || 1;
  const usableW = width - padding * 2;
  const usableH = height - padding * 2;

  const coords = numeric.map((val, idx) => {
    const x = numeric.length === 1 ? width / 2 : padding + (idx / (numeric.length - 1)) * usableW;
    const y = padding + usableH - ((val - min) / range) * usableH;
    return { x: Number(x.toFixed(1)), y: Number(y.toFixed(1)) };
  });

  const points = coords.map((c) => `${c.x},${c.y}`).join(' ');
  return {
    points,
    lastPoint: coords[coords.length - 1],
    min,
    max,
  };
}

const SparklineSvg = ({ values, colorClass, label }) => {
  const { points, lastPoint } = useMemo(() => buildSparklinePoints(values), [values]);

  if (!points) {
    return (
      <div className="h-12 flex items-center justify-center rounded-xl fleet-surface-muted text-[10px] font-medium text-slate-400 dark:text-slate-500">
        Aguardando amostras...
      </div>
    );
  }

  return (
    <div className="relative w-full h-12 rounded-xl fleet-surface-muted px-2 py-1 overflow-hidden">
      <svg
        viewBox="0 0 220 52"
        preserveAspectRatio="none"
        role="img"
        aria-label={label}
        className="w-full h-full overflow-visible"
      >
        <line
          x1="4"
          y1="26"
          x2="216"
          y2="26"
          strokeWidth="1"
          strokeDasharray="3 3"
          className="stroke-current text-slate-300 dark:text-fleet-titanium/60"
        />
        <polyline
          fill="none"
          strokeWidth="2.2"
          strokeLinecap="round"
          strokeLinejoin="round"
          points={points}
          className={`stroke-current ${colorClass}`}
        />
        {lastPoint && (
          <circle
            cx={lastPoint.x}
            cy={lastPoint.y}
            r="3.2"
            className={`fill-current ${colorClass}`}
          />
        )}
      </svg>
    </div>
  );
};

function getRssiMeta(rssi) {
  if (rssi === null || rssi === undefined || Number.isNaN(Number(rssi))) {
    return { label: 'Sem sinal', badgeClass: 'fleet-surface-muted text-slate-500 dark:text-slate-400' };
  }
  const val = Number(rssi);
  if (val >= -65) {
    return {
      label: 'Excelente',
      badgeClass: 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border border-emerald-500/25',
    };
  }
  if (val >= -80) {
    return {
      label: 'Estável',
      badgeClass: 'bg-amber-500/10 text-amber-700 dark:text-amber-400 border border-amber-500/25',
    };
  }
  return {
    label: 'Sinal Fraco',
    badgeClass: 'bg-rose-500/10 text-rose-700 dark:text-rose-400 border border-rose-500/25',
  };
}

export const TelemetryMetricsGrid = ({
  telemetria = [],
  dispositivo = null,
  loading = false,
  compact = false,
}) => {
  const orderedFrames = useMemo(() => {
    if (!Array.isArray(telemetria)) return [];
    return [...telemetria].sort((a, b) => {
      const ta = a?.recebido_em ? new Date(a.recebido_em).getTime() : Number(a?.id_telemetria || 0);
      const tb = b?.recebido_em ? new Date(b.recebido_em).getTime() : Number(b?.id_telemetria || 0);
      return ta - tb;
    });
  }, [telemetria]);

  const latest = orderedFrames.length > 0 ? orderedFrames[orderedFrames.length - 1] : null;
  const recentWindow = orderedFrames.slice(-24);

  const speedSeries = useMemo(
    () => recentWindow.map((item) => item?.velocidade_kmh).filter((v) => v !== null && v !== undefined),
    [recentWindow]
  );
  const tempSeries = useMemo(
    () => recentWindow.map((item) => item?.temperatura_c).filter((v) => v !== null && v !== undefined),
    [recentWindow]
  );
  const distSeries = useMemo(
    () => recentWindow.map((item) => item?.distancia_obstaculo_cm).filter((v) => v !== null && v !== undefined),
    [recentWindow]
  );

  const velocidade = latest?.velocidade_kmh !== undefined && latest?.velocidade_kmh !== null ? Number(latest.velocidade_kmh) : null;
  const temperatura = latest?.temperatura_c !== undefined && latest?.temperatura_c !== null ? Number(latest.temperatura_c) : null;
  const umidade = latest?.umidade_pct !== undefined && latest?.umidade_pct !== null ? Number(latest.umidade_pct) : null;
  const distancia = latest?.distancia_obstaculo_cm !== undefined && latest?.distancia_obstaculo_cm !== null ? Number(latest.distancia_obstaculo_cm) : null;
  const bateria = latest?.bateria_v !== undefined && latest?.bateria_v !== null ? Number(latest.bateria_v) : null;
  const rssi = latest?.rssi_dbm ?? dispositivo?.rssi_dbm ?? null;

  const ignicaoBloqueada = Boolean(dispositivo?.ignicao_bloqueada ?? latest?.ignicao_bloqueada);
  const buzzerAtivo = Boolean(dispositivo?.buzzer_ativo ?? latest?.buzzer_ativo);
  const impactoDetectado = Boolean(latest?.impacto_detectado);

  const speedCritical = velocidade !== null && velocidade > 80;
  const tempCritical = temperatura !== null && temperatura >= 85;
  const tempWarn = temperatura !== null && temperatura >= 45 && temperatura < 85;
  const distCritical = distancia !== null && distancia <= 30;
  const distWarn = distancia !== null && distancia > 30 && distancia <= 80;
  const batteryLow = bateria !== null && bateria < 11.8;

  const rssiMeta = getRssiMeta(rssi);

  const gridCols = compact
    ? 'grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3'
    : 'grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-4';

  return (
    <div className="space-y-3">
      {impactoDetectado && (
        <div
          role="alert"
          className="rounded-2xl p-3.5 bg-rose-500/10 border border-rose-500/35 text-rose-700 dark:text-rose-300 flex items-center justify-between gap-3"
        >
          <div className="flex items-center gap-2.5 text-xs font-bold">
            <ShieldAlert className="w-4 h-4 shrink-0 text-rose-600 dark:text-rose-400" />
            <span>Impacto físico detectado no último pacote de telemetria ({latest?.placa || dispositivo?.placa || 'Veículo'}).</span>
          </div>
          <span className="px-2 py-0.5 rounded-full text-[10px] font-black uppercase bg-alert-vencida text-white shrink-0">
            Colisão
          </span>
        </div>
      )}

      <div className={gridCols}>
        {/* 1. Velocidade km/h */}
        <div className="fleet-card-surface rounded-2xl p-4 space-y-3 transition-all">
          <div className="flex items-center justify-between gap-2">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Velocidade Instantânea
            </span>
            <div className="p-2 rounded-xl fleet-surface-muted text-sky-600 dark:text-sky-400">
              <Gauge className="w-4 h-4" />
            </div>
          </div>

          <div className="flex items-baseline justify-between gap-2">
            <div
              className={`font-mono text-2xl sm:text-3xl font-extrabold tracking-tight ${
                speedCritical ? 'text-rose-600 dark:text-rose-400' : 'text-slate-900 dark:text-white'
              }`}
            >
              {loading && velocidade === null ? '—' : velocidade !== null ? `${velocidade.toFixed(1)}` : '—'}
              <span className="text-xs font-semibold text-slate-500 dark:text-slate-400 ml-1">km/h</span>
            </div>
            <span
              className={`px-2.5 py-0.5 rounded-full text-[10px] font-bold ${
                speedCritical
                  ? 'bg-rose-500/10 text-rose-700 dark:text-rose-400 border border-rose-500/25'
                  : 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border border-emerald-500/25'
              }`}
            >
              {speedCritical ? 'Excesso (>80)' : 'Normal'}
            </span>
          </div>

          {!compact && (
            <SparklineSvg
              values={speedSeries}
              colorClass={speedCritical ? 'text-rose-500 dark:text-rose-400' : 'text-sky-500 dark:text-sky-400'}
              label="Gráfico de tendência de velocidade em km/h"
            />
          )}
        </div>

        {/* 2. Temperatura °C & Umidade % */}
        <div className="fleet-card-surface rounded-2xl p-4 space-y-3 transition-all">
          <div className="flex items-center justify-between gap-2">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Temperatura Motor / Cabine
            </span>
            <div className="p-2 rounded-xl fleet-surface-muted text-amber-600 dark:text-amber-400">
              <Thermometer className="w-4 h-4" />
            </div>
          </div>

          <div className="flex items-baseline justify-between gap-2">
            <div
              className={`font-mono text-2xl sm:text-3xl font-extrabold tracking-tight ${
                tempCritical
                  ? 'text-rose-600 dark:text-rose-400'
                  : tempWarn
                  ? 'text-amber-600 dark:text-amber-400'
                  : 'text-slate-900 dark:text-white'
              }`}
            >
              {loading && temperatura === null ? '—' : temperatura !== null ? `${temperatura.toFixed(1)}` : '—'}
              <span className="text-xs font-semibold text-slate-500 dark:text-slate-400 ml-1">°C</span>
            </div>

            <div className="flex items-center gap-1.5">
              {umidade !== null && (
                <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[10px] font-semibold fleet-surface-muted text-slate-600 dark:text-slate-300">
                  <Droplets className="w-3 h-3 text-sky-500" />
                  {umidade.toFixed(0)}%
                </span>
              )}
              <span
                className={`px-2 py-0.5 rounded-full text-[10px] font-bold ${
                  tempCritical
                    ? 'bg-rose-500/10 text-rose-700 dark:text-rose-400 border border-rose-500/25'
                    : tempWarn
                    ? 'bg-amber-500/10 text-amber-700 dark:text-amber-400 border border-amber-500/25'
                    : 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border border-emerald-500/25'
                }`}
              >
                {tempCritical ? 'Crítica' : tempWarn ? 'Elevada' : 'Estável'}
              </span>
            </div>
          </div>

          {!compact && (
            <SparklineSvg
              values={tempSeries}
              colorClass={
                tempCritical
                  ? 'text-rose-500 dark:text-rose-400'
                  : tempWarn
                  ? 'text-amber-500 dark:text-amber-400'
                  : 'text-emerald-500 dark:text-emerald-400'
              }
              label="Gráfico de tendência de temperatura em graus Celsius"
            />
          )}
        </div>

        {/* 3. Distância Obstáculo cm */}
        <div className="fleet-card-surface rounded-2xl p-4 space-y-3 transition-all">
          <div className="flex items-center justify-between gap-2">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Sensor Obstáculo (HC-SR04)
            </span>
            <div className="p-2 rounded-xl fleet-surface-muted text-light-orange dark:text-fleet-copperGlow">
              <Radar className="w-4 h-4" />
            </div>
          </div>

          <div className="flex items-baseline justify-between gap-2">
            <div
              className={`font-mono text-2xl sm:text-3xl font-extrabold tracking-tight ${
                distCritical
                  ? 'text-rose-600 dark:text-rose-400'
                  : distWarn
                  ? 'text-amber-600 dark:text-amber-400'
                  : 'text-slate-900 dark:text-white'
              }`}
            >
              {loading && distancia === null ? '—' : distancia !== null ? `${distancia.toFixed(0)}` : '—'}
              <span className="text-xs font-semibold text-slate-500 dark:text-slate-400 ml-1">cm</span>
            </div>
            <span
              className={`px-2.5 py-0.5 rounded-full text-[10px] font-bold ${
                distCritical
                  ? 'bg-rose-500/10 text-rose-700 dark:text-rose-400 border border-rose-500/25'
                  : distWarn
                  ? 'bg-amber-500/10 text-amber-700 dark:text-amber-400 border border-amber-500/25'
                  : 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border border-emerald-500/25'
              }`}
            >
              {distCritical ? 'Proximidade Crítica' : distWarn ? 'Atenção' : 'Livre'}
            </span>
          </div>

          {!compact && (
            <SparklineSvg
              values={distSeries}
              colorClass={
                distCritical
                  ? 'text-rose-500 dark:text-rose-400'
                  : 'text-light-orange dark:text-fleet-copperGlow'
              }
              label="Gráfico de tendência de distância até obstáculo em centímetros"
            />
          )}
        </div>

        {/* 4. Bateria V */}
        <div className="fleet-card-surface rounded-2xl p-4 space-y-2.5 transition-all">
          <div className="flex items-center justify-between gap-2">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Tensão da Bateria
            </span>
            <div className="p-2 rounded-xl fleet-surface-muted text-emerald-600 dark:text-emerald-400">
              <BatteryCharging className="w-4 h-4" />
            </div>
          </div>

          <div className="flex items-baseline justify-between gap-2">
            <div
              className={`font-mono text-2xl font-extrabold tracking-tight ${
                batteryLow ? 'text-rose-600 dark:text-rose-400' : 'text-slate-900 dark:text-white'
              }`}
            >
              {loading && bateria === null ? '—' : bateria !== null ? `${bateria.toFixed(2)}` : '—'}
              <span className="text-xs font-semibold text-slate-500 dark:text-slate-400 ml-1">V</span>
            </div>
            <span
              className={`px-2.5 py-0.5 rounded-full text-[10px] font-bold ${
                batteryLow
                  ? 'bg-rose-500/10 text-rose-700 dark:text-rose-400 border border-rose-500/25'
                  : 'bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 border border-emerald-500/25'
              }`}
            >
              {bateria === null ? 'Sem leitura' : batteryLow ? 'Bateria Baixa' : 'Carga Nominal'}
            </span>
          </div>

          <div className="text-[11px] text-slate-500 dark:text-slate-400 flex items-center justify-between pt-1 border-t border-slate-100 dark:border-fleet-titanium/35">
            <span>Odômetro Delta</span>
            <span className="font-mono font-bold text-slate-700 dark:text-slate-200">
              {latest?.delta_km !== undefined ? `+${Number(latest.delta_km).toFixed(2)} km` : '0.00 km'}
            </span>
          </div>
        </div>

        {/* 5. RSSI dBm */}
        <div className="fleet-card-surface rounded-2xl p-4 space-y-2.5 transition-all">
          <div className="flex items-center justify-between gap-2">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Sinal Wi-Fi ESP32 (RSSI)
            </span>
            <div className="p-2 rounded-xl fleet-surface-muted text-sky-600 dark:text-sky-400">
              <Wifi className="w-4 h-4" />
            </div>
          </div>

          <div className="flex items-baseline justify-between gap-2">
            <div className="font-mono text-2xl font-extrabold tracking-tight text-slate-900 dark:text-white">
              {rssi !== null && rssi !== undefined ? `${rssi}` : '—'}
              <span className="text-xs font-semibold text-slate-500 dark:text-slate-400 ml-1">dBm</span>
            </div>
            <span className={`px-2.5 py-0.5 rounded-full text-[10px] font-bold ${rssiMeta.badgeClass}`}>
              {rssiMeta.label}
            </span>
          </div>

          <div className="text-[11px] text-slate-500 dark:text-slate-400 flex items-center justify-between pt-1 border-t border-slate-100 dark:border-fleet-titanium/35">
            <span className="inline-flex items-center gap-1">
              <Activity className="w-3 h-3" />
              Uptime Firmware
            </span>
            <span className="font-mono font-bold text-slate-700 dark:text-slate-200">
              {latest?.uptime_s !== undefined ? `${latest.uptime_s}s` : '—'}
            </span>
          </div>
        </div>

        {/* 6. Estado Ignição & Buzzer */}
        <div className="fleet-card-surface rounded-2xl p-4 space-y-2.5 transition-all">
          <div className="flex items-center justify-between gap-2">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400">
              Atuadores Embarcados
            </span>
            <span className="text-[10px] font-mono font-bold px-2 py-0.5 rounded-full fleet-surface-muted text-slate-600 dark:text-slate-300">
              {dispositivo?.device_id || latest?.device_id || 'ESP32'}
            </span>
          </div>

          <div className="grid grid-cols-2 gap-2 pt-0.5">
            <div
              className={`rounded-xl p-2.5 border flex flex-col gap-1 ${
                ignicaoBloqueada
                  ? 'bg-rose-500/10 border-rose-500/30 text-rose-700 dark:text-rose-300'
                  : 'bg-emerald-500/10 border-emerald-500/30 text-emerald-700 dark:text-emerald-300'
              }`}
            >
              <div className="flex items-center gap-1.5 text-[10px] font-bold uppercase tracking-wide">
                {ignicaoBloqueada ? <Lock className="w-3.5 h-3.5" /> : <Unlock className="w-3.5 h-3.5" />}
                <span>Ignição</span>
              </div>
              <div className="text-xs font-black">
                {ignicaoBloqueada ? 'BLOQUEADA' : 'LIBERADA'}
              </div>
            </div>

            <div
              className={`rounded-xl p-2.5 border flex flex-col gap-1 ${
                buzzerAtivo
                  ? 'bg-amber-500/10 border-amber-500/30 text-amber-700 dark:text-amber-300'
                  : 'fleet-surface-muted border-slate-200 dark:border-fleet-titanium/35 text-slate-700 dark:text-slate-300'
              }`}
            >
              <div className="flex items-center gap-1.5 text-[10px] font-bold uppercase tracking-wide">
                {buzzerAtivo ? <Volume2 className="w-3.5 h-3.5" /> : <VolumeX className="w-3.5 h-3.5" />}
                <span>Buzzer</span>
              </div>
              <div className="text-xs font-black">
                {buzzerAtivo ? 'ATIVO' : 'SILENCIOSO'}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default TelemetryMetricsGrid;
