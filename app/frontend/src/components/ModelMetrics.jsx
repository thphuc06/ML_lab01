import { number } from "../format.js";

export default function ModelMetrics({ meta }) {
  const { r2, rmse, mae } = meta.cv ?? {};
  return (
    <section className="card" aria-labelledby="metrics-title">
      <h2 id="metrics-title">Đánh giá chéo mô hình {meta.model}</h2>
      {meta.cv ? (
        <dl className="metric-row">
          <div><dt className="metric-label">R²</dt><dd className="metric-value">{r2 == null ? "Chưa có" : r2.toFixed(3).replace(".", ",")}</dd></div>
          <div><dt className="metric-label">RMSE</dt><dd className="metric-value">{rmse == null ? "Chưa có" : `${number(rmse)} km`}</dd></div>
          <div><dt className="metric-label">MAE</dt><dd className="metric-value">{mae == null ? "Chưa có" : `${number(mae)} km`}</dd></div>
        </dl>
      ) : <p className="card-description">Chưa có kết quả đánh giá chéo.</p>}
    </section>
  );
}
