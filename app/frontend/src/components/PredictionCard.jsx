import { km } from "../format.js";

export default function PredictionCard({ result, loading, message }) {
  return (
    <section className="card prediction" aria-labelledby="prediction-title">
      <h2 id="prediction-title">Quãng đường thực tế ước tính</h2>
      <div role="status" aria-atomic="true">
        {result ? (
          <>
            <p className="big-number">{km(result.prediction_km)} <span>km</span></p>
            {result.pi_low_km != null && result.pi_high_km != null ? (
              <>
                <dl className="interval">
                  <dt>Khoảng dự báo 95%</dt>
                  <dd>{km(result.pi_low_km)}–{km(result.pi_high_km)} km</dd>
                </dl>
                <p className="interval-note">Khoảng dự báo cho một xe mới có các thông số đã nhập.</p>
              </>
            ) : <p className="interval-note">Chưa có khoảng dự báo 95% cho mô hình này.</p>}
          </>
        ) : <p className="placeholder">{loading ? "Đang tính dự đoán…" : message}</p>}
      </div>
    </section>
  );
}
