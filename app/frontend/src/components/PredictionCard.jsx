// Thẻ hiển thị kết quả dự đoán. Chủ: TV3.
// props: result = {prediction_km, pi_low_km, pi_high_km, warnings} hoặc null
export default function PredictionCard({ result }) {
  return (
    <div className="card prediction">
      <h2>Quãng đường dự đoán</h2>
      {result ? (
        <>
          <div className="big-number">
            {Math.round(result.prediction_km)} <span>km</span>
          </div>
          <p className="muted">
            Khoảng dự báo 95%: {Math.round(result.pi_low_km)}–{Math.round(result.pi_high_km)} km
          </p>
          {/* TODO(TV3): thanh trực quan khoảng dự báo, giải thích ngắn "khoảng dự báo" nghĩa là gì */}
        </>
      ) : (
        <p className="placeholder">Nhập thông số để xem dự đoán</p>
      )}
    </div>
  );
}
