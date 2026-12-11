import { lazy, Suspense, useEffect, useMemo, useState } from "react";
import { getMeta, predict } from "./api.js";
import { parseNumeric } from "./format.js";
import PredictForm from "./components/PredictForm.jsx";
import PredictionCard from "./components/PredictionCard.jsx";
import ExtrapolationWarning from "./components/ExtrapolationWarning.jsx";
import ModelMetrics from "./components/ModelMetrics.jsx";

const EffectChart = lazy(() => import("./components/EffectChart.jsx"));
const DataExplorer = lazy(() => import("./components/DataExplorer.jsx"));

function validateInputs(features, inputs) {
  const values = {};
  const errors = {};
  for (const feature of features) {
    const { name, kind, levels } = feature;
    const value = inputs[name];
    if (kind === "numeric") {
      const parsed = parseNumeric(value);
      if (!Number.isFinite(parsed)) {
        errors[name] = value?.trim() ? "Nhập một số hợp lệ." : "Nhập giá trị cho trường này.";
      }
      values[name] = parsed;
    } else {
      if (!levels.includes(value)) errors[name] = "Chọn một giá trị trong danh sách.";
      values[name] = value;
    }
  }
  return { values: Object.keys(errors).length ? null : values, errors };
}

function LoadError({ message, onRetry }) {
  return (
    <div className="alert wide">
      <p role="alert">{message}</p>
      <button onClick={onRetry}>Thử tải lại</button>
    </div>
  );
}

export default function App() {
  const [meta, setMeta] = useState(null);
  const [inputs, setInputs] = useState({});
  const [metaError, setMetaError] = useState(null);
  const [attempt, setAttempt] = useState(0);
  const [predictionAttempt, setPredictionAttempt] = useState(0);
  const [outcome, setOutcome] = useState(null);

  useEffect(() => {
    const controller = new AbortController();
    getMeta(controller.signal).then((metadata) => {
      if (controller.signal.aborted) return;
      setInputs(Object.fromEntries(metadata.features.map((f) => [
        f.name, f.kind === "numeric" ? String(f.default).replace(".", ",") : f.default,
      ])));
      setMeta(metadata);
    }).catch((error) => {
      if (!controller.signal.aborted) setMetaError(error.message);
    });
    return () => controller.abort();
  }, [attempt]);

  const { values, errors } = useMemo(() => validateInputs(meta?.features ?? [], inputs), [meta, inputs]);
  useEffect(() => {
    if (!meta || !values) return;
    const controller = new AbortController();
    const timer = setTimeout(() => {
      predict(values, controller.signal).then((result) => {
        if (!controller.signal.aborted) setOutcome({ values, predictionAttempt, result });
      }).catch((error) => {
        if (!controller.signal.aborted) setOutcome({ values, predictionAttempt, error });
      });
    }, 250);
    return () => {
      clearTimeout(timer);
      controller.abort();
    };
  }, [meta, values, predictionAttempt]);

  const current = meta && values && outcome?.values === values
    && outcome.predictionAttempt === predictionAttempt ? outcome : null;

  return (
    <div className="page">
      <a className="skip" href="#main">Đến nội dung chính</a>
      <div className="masthead">
        <span className="brand">
          <span className="brand-mark" aria-hidden="true">EV</span>
          EV Range Lab
        </span>
        {meta && <span className="badge">Hồi quy tuyến tính đa biến</span>}
      </div>
      <header className="header">
        <h1>Dự đoán quãng đường xe điện</h1>
        <p className="subtitle">Nhập thông số xe để xem quãng đường dự đoán.</p>
      </header>
      <main className="grid" id="main" tabIndex={-1}>
        {metaError && (
          <LoadError message={metaError} onRetry={() => { setMetaError(null); setAttempt(attempt + 1); }} />
        )}
        {!meta && !metaError && <p className="placeholder wide" role="status">Đang tải thông số xe…</p>}
        {meta && (
          <>
            <section className="card form-card" aria-labelledby="form-title">
              <h2 id="form-title">Thông số xe</h2>
              <p className="card-description">Kết quả tự cập nhật khi bạn thay đổi thông số.</p>
              <PredictForm features={meta.features} values={inputs} onChange={setInputs}
                errors={{ ...errors, ...current?.error?.fields }} />
            </section>
            <div className="column">
              <PredictionCard result={current?.result} loading={Boolean(values && !current)}
                message={current?.error ? "Chưa có dự đoán." : "Điền thông số hợp lệ để xem dự đoán."} />
              {current?.error && (
                <div className="alert">
                  <p role="alert">{current.error.message}</p>
                  {!Object.keys(current.error.fields ?? {}).length && (
                    <button onClick={() => setPredictionAttempt(predictionAttempt + 1)}>Thử dự đoán lại</button>
                  )}
                </div>
              )}
              <ExtrapolationWarning warnings={current?.result?.warnings ?? []} />
              <ModelMetrics meta={meta} />
            </div>
            <Suspense fallback={<p className="card wide chart-placeholder" role="status">Đang tải biểu đồ…</p>}>
              <EffectChart features={meta.features} values={values} />
              <DataExplorer features={meta.features} />
            </Suspense>
          </>
        )}
      </main>
    </div>
  );
}
