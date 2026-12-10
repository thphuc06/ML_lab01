import { useEffect, useState } from "react";
import { featureLabel, levelLabel } from "../format.js";

export function useChartData(load, delay = 0) {
  const [attempt, setAttempt] = useState(0);
  const [outcome, setOutcome] = useState(null);
  useEffect(() => {
    if (!load) return;
    const controller = new AbortController();
    const timer = setTimeout(() => {
      load(controller.signal).then((data) => {
        if (!controller.signal.aborted) setOutcome({ load, attempt, data });
      }).catch((error) => {
        if (!controller.signal.aborted) setOutcome({ load, attempt, error: error.message });
      });
    }, delay);
    return () => {
      clearTimeout(timer);
      controller.abort();
    };
  }, [load, delay, attempt]);

  const current = load && outcome?.load === load && outcome.attempt === attempt ? outcome : {};
  return { ...current, retry: () => setAttempt(attempt + 1) };
}

export function categoryTick(value) {
  if (value === "Small Passenger Van") return "Van nhỏ";
  if (value === "Coupe/Cabriolet") return "Coupé/Cabrio";
  return value === "Station/Estate" ? levelLabel(value) : value;
}

export default function ChartPanel({ id, title, description, features, selected, onChange, data, empty, children }) {
  return (
    <section className="card wide" aria-labelledby={`${id}-title`}>
      <div className="chart-heading">
        <div>
          <h2 id={`${id}-title`}>{title}</h2>
          <p className="card-description">{description}</p>
        </div>
        <label htmlFor={id}>
          Biến {id === "effect" ? "thay đổi" : "quan sát"}
          <select id={id} value={selected} onChange={(event) => onChange(event.target.value)}>
            {features.map((feature) => (
              <option key={feature.name} value={feature.name}>{featureLabel(feature)}</option>
            ))}
          </select>
        </label>
      </div>
      <div className="chart-shell">
        {data.error ? (
          <div className="alert">
            <p role="alert">{data.error}</p>
            <button onClick={data.retry}>Thử tải biểu đồ lại</button>
          </div>
        ) : data.data?.length ? children : (
          <p className="chart-placeholder placeholder" role="status">
            {empty || (data.data ? "Chưa có dữ liệu cho biến này." : "Đang tải biểu đồ…")}
          </p>
        )}
      </div>
    </section>
  );
}
