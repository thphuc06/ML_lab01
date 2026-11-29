// Bố cục trang và state chung. Chủ: TV3.
import { useEffect, useState } from "react";
import { getHealth, getMeta } from "./api.js";
import PredictForm from "./components/PredictForm.jsx";
import PredictionCard from "./components/PredictionCard.jsx";
import ExtrapolationWarning from "./components/ExtrapolationWarning.jsx";
import EffectChart from "./components/EffectChart.jsx";
import DataExplorer from "./components/DataExplorer.jsx";
import ModelMetrics from "./components/ModelMetrics.jsx";

export default function App() {
  const [health, setHealth] = useState(null);
  const [meta, setMeta] = useState(null);
  const [inputs, setInputs] = useState({});
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    getHealth().then(setHealth).catch((e) => setError(e.message));
    getMeta()
      .then((m) => {
        setMeta(m);
        // TODO(TV3): khởi tạo inputs từ m.features[].default
      })
      .catch((e) => setError(e.message));
  }, []);

  // TODO(TV3): khi inputs đổi thì gọi predict(inputs) -> setResult (có thể debounce)

  return (
    <div className="page">
      <header className="header">
        <h1>Dự đoán quãng đường xe điện</h1>
        <p className="subtitle">
          Hồi quy tuyến tính trên dữ liệu EV Specs 2025
          {health && <span className="badge">{health.model_loaded ? `Mô hình ${health.model}` : "Chưa nạp mô hình"}</span>}
        </p>
      </header>

      {error && <div className="alert">Backend: {error}</div>}

      <main className="grid">
        <section className="card form-card">
          <h2>Thông số xe</h2>
          <PredictForm features={meta?.features ?? []} values={inputs} onChange={setInputs} />
        </section>

        <section className="column">
          <PredictionCard result={result} />
          <ExtrapolationWarning warnings={result?.warnings ?? []} />
          <ModelMetrics meta={meta} />
        </section>

        <section className="card wide">
          <h2>Ảnh hưởng của từng biến tới dự đoán</h2>
          <EffectChart features={meta?.features ?? []} values={inputs} />
        </section>

        <section className="card wide">
          <h2>Xu hướng trong dữ liệu</h2>
          <DataExplorer features={meta?.features ?? []} />
        </section>
      </main>
    </div>
  );
}
