import { useMemo, useState } from "react";
import { CartesianGrid, ResponsiveContainer, Scatter, ScatterChart, Tooltip, XAxis, YAxis } from "recharts";
import { getData } from "../api.js";
import { featureLabel, km, levelLabel, number } from "../format.js";
import ChartPanel, { categoryTick, useChartData } from "./ChartPanel.jsx";

function ObservedTooltip({ active, payload, feature }) {
  const point = payload?.[0]?.payload;
  if (!active || !point) return null;
  const value = feature.kind === "numeric" ? number(point.x) : levelLabel(point.x);
  return (
    <div className="chart-tooltip">
      <strong>{point.label}</strong>
      <p>{feature.label} · {value}{feature.unit ? ` ${feature.unit}` : ""}</p>
      <p>Quan sát {km(point.y)} km</p>
    </div>
  );
}

export default function DataExplorer({ features }) {
  const [name, setName] = useState(features[0].name);
  const feature = features.find((item) => item.name === name);
  const categorical = feature.kind === "categorical";
  const load = useMemo(() => (signal) => getData(name, signal), [name]);
  const series = useChartData(load);

  return (
    <ChartPanel id="observed" title="Khám phá dữ liệu quan sát"
      description="Mỗi điểm là một phiên bản xe trong bộ dữ liệu EV Specs 2025."
      features={features} selected={name} onChange={setName} data={series}>
      <figure aria-label="Biểu đồ phân tán của dữ liệu quan sát">
        <figcaption className="chart-key">
          <span><i className="dot" aria-hidden="true" /> {series.data?.length} quan sát</span>
        </figcaption>
        <p className="chart-x-axis">{categorical ? feature.label : "Quãng đường quan sát (km)"}</p>
        <div className="chart-plot">
          <ResponsiveContainer width="100%" height="100%" initialDimension={{ width: 320, height: 290 }}>
            <ScatterChart margin={{ top: 8, right: 22, bottom: 4, left: 0 }}>
              <CartesianGrid stroke="var(--line)" strokeDasharray="3 4" />
              <XAxis type="number" dataKey={categorical ? "y" : "x"} domain={["dataMin", "dataMax"]}
                tick={{ fill: "var(--muted)", fontSize: 12 }} tickFormatter={categorical ? km : number} />
              {categorical ? (
                <YAxis type="category" dataKey="x" domain={feature.levels} allowDuplicatedCategory={false}
                  width={100} tick={{ fill: "var(--muted)", fontSize: 12 }} tickFormatter={categoryTick} />
              ) : (
                <YAxis type="number" dataKey="y" domain={["dataMin", "dataMax"]}
                  width={50} tick={{ fill: "var(--muted)", fontSize: 12 }} tickFormatter={km} />
              )}
              <Tooltip content={<ObservedTooltip feature={feature} />} />
              <Scatter data={series.data} fill="var(--accent)" fillOpacity={0.58} isAnimationActive={false} />
            </ScatterChart>
          </ResponsiveContainer>
        </div>
        <p className="chart-axis">{categorical ? "Quãng đường quan sát (km)" : featureLabel(feature)}</p>
      </figure>
    </ChartPanel>
  );
}
