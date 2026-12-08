import { useMemo, useState } from "react";
import {
  Area, Bar, CartesianGrid, ComposedChart, Line, ReferenceLine, ResponsiveContainer,
  Scatter, Tooltip, XAxis, YAxis,
} from "recharts";
import { getEffect } from "../api.js";
import { featureLabel, km, levelLabel, number } from "../format.js";
import ChartPanel, { categoryTick, useChartData } from "./ChartPanel.jsx";

function EffectTooltip({ active, payload, feature }) {
  const point = payload?.[0]?.payload;
  if (!active || !point) return null;
  const value = feature.kind === "numeric" ? number(point.x) : levelLabel(point.x);
  return (
    <div className="chart-tooltip">
      <strong>{value}{feature.unit ? ` ${feature.unit}` : ""}</strong>
      <p>Dự đoán {km(point.prediction_km)} km</p>
      {point.interval && <p>Khoảng dự báo 95% {km(point.pi_low_km)}–{km(point.pi_high_km)} km</p>}
    </div>
  );
}

export default function EffectChart({ features, values }) {
  const [vary, setVary] = useState(features[0].name);
  const feature = features.find((item) => item.name === vary);
  const categorical = feature.kind === "categorical";
  const load = useMemo(() => values && ((signal) => getEffect(values, vary, signal)), [values, vary]);
  const series = useChartData(load, 250);
  const points = series.data?.map((point) => ({
    ...point,
    interval: point.pi_low_km != null && point.pi_high_km != null ? [point.pi_low_km, point.pi_high_km] : null,
  }));
  const hasInterval = Boolean(points?.some((point) => point.interval));
  const current = values?.[vary];
  const markCurrent = current !== undefined && (categorical || (current >= feature.min && current <= feature.max));
  const minimum = points ? Math.floor(Math.min(...points.map((p) => p.pi_low_km ?? p.prediction_km)) / 20) * 20 : 0;
  const maximum = points ? Math.ceil(Math.max(...points.map((p) => p.pi_high_km ?? p.prediction_km)) / 20) * 20 : 0;
  const range = minimum === maximum ? [minimum - 10, maximum + 10] : [minimum, maximum];

  return (
    <ChartPanel id="effect" title="Ảnh hưởng tới dự đoán"
      description="Thay đổi một biến. Các thông số khác giữ nguyên theo giá trị đang nhập."
      features={features} selected={vary} onChange={setVary} data={series}
      empty={values ? null : "Điền thông số hợp lệ để xem ảnh hưởng của từng biến."}>
      <figure aria-label={hasInterval ? "Dự đoán và khoảng dự báo 95% theo biến đã chọn" : "Dự đoán theo biến đã chọn"}>
        <figcaption className="chart-key">
          <span><i className={categorical ? "dot" : undefined} aria-hidden="true" /> Dự đoán</span>
          {hasInterval && <span><i className="band" aria-hidden="true" /> Khoảng dự báo 95%</span>}
          {markCurrent && <span><i className="marker" aria-hidden="true" /> Giá trị đang nhập</span>}
        </figcaption>
        {!markCurrent && <p className="chart-x-axis">Giá trị đang nhập nằm ngoài miền vẽ.</p>}
        <p className="chart-x-axis">{categorical ? feature.label : "Quãng đường dự đoán (km)"}</p>
        <div className="chart-plot">
          <ResponsiveContainer width="100%" height="100%" initialDimension={{ width: 320, height: 290 }}>
            {categorical ? (
              <ComposedChart layout="vertical" data={points} margin={{ top: 8, right: 22, bottom: 4, left: 0 }}>
                <CartesianGrid horizontal={false} stroke="var(--line)" strokeDasharray="3 4" />
                <XAxis type="number" domain={range} allowDataOverflow tick={{ fill: "var(--muted)", fontSize: 12 }} tickFormatter={km} />
                <YAxis type="category" dataKey="x" width={100} tick={{ fill: "var(--muted)", fontSize: 12 }} tickFormatter={categoryTick} />
                {markCurrent && <ReferenceLine y={current} stroke="var(--green)" strokeDasharray="6 4" />}
                <Tooltip content={<EffectTooltip feature={feature} />} />
                {hasInterval && <Bar dataKey="interval" fill="var(--accent-soft)" stroke="var(--accent)" barSize={12} isAnimationActive={false} />}
                <Scatter dataKey="prediction_km" fill="var(--accent)" isAnimationActive={false} />
              </ComposedChart>
            ) : (
              <ComposedChart data={points} margin={{ top: 8, right: 22, bottom: 4, left: 0 }}>
                <CartesianGrid vertical={false} stroke="var(--line)" strokeDasharray="3 4" />
                <XAxis type="number" dataKey="x" domain={["dataMin", "dataMax"]} tick={{ fill: "var(--muted)", fontSize: 12 }} tickFormatter={number} />
                <YAxis domain={range} allowDataOverflow width={50} tick={{ fill: "var(--muted)", fontSize: 12 }} tickFormatter={km} />
                <Tooltip content={<EffectTooltip feature={feature} />} />
                {hasInterval && <Area dataKey="interval" stroke="none" fill="var(--accent-soft)" fillOpacity={1} isAnimationActive={false} />}
                <Line dataKey="prediction_km" stroke="var(--accent)" strokeWidth={2.5} dot={false} isAnimationActive={false} />
                {markCurrent && <ReferenceLine x={current} stroke="var(--green)" strokeDasharray="6 4" />}
              </ComposedChart>
            )}
          </ResponsiveContainer>
        </div>
        <p className="chart-axis">{categorical ? "Quãng đường dự đoán (km)" : featureLabel(feature)}</p>
      </figure>
    </ChartPanel>
  );
}
