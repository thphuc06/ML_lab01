// Hiệu năng mô hình (R², RMSE, MAE trên đánh giá chéo). Chủ: TV3.
// props: meta từ /api/meta hoặc null
export default function ModelMetrics({ meta }) {
  if (!meta) return null;
  const { r2, rmse, mae } = meta.cv;
  return (
    <div className="card metrics">
      <h2>Mô hình {meta.model}</h2>
      <div className="metric-row">
        <div>
          <span className="metric-value">{r2.toFixed(3)}</span>
          <span className="metric-label">R² (CV)</span>
        </div>
        <div>
          <span className="metric-value">{rmse.toFixed(1)}</span>
          <span className="metric-label">RMSE (km)</span>
        </div>
        <div>
          <span className="metric-value">{mae.toFixed(1)}</span>
          <span className="metric-label">MAE (km)</span>
        </div>
      </div>
      <p className="muted formula">{meta.formula}</p>
    </div>
  );
}
