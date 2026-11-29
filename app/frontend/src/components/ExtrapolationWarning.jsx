// Cảnh báo khi giá trị nhập nằm ngoài vùng dữ liệu đã train. Chủ: TV3.
// props: warnings = string[] (từ /api/predict)
export default function ExtrapolationWarning({ warnings }) {
  if (!warnings.length) return null;
  return (
    <div className="alert warning">
      <strong>Ngoài vùng dữ liệu đã train</strong>
      <ul>
        {warnings.map((w) => (
          <li key={w}>{w}</li>
        ))}
      </ul>
    </div>
  );
}
