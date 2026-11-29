// Biểu đồ: dự đoán thay đổi thế nào khi một biến thay đổi, các biến khác giữ nguyên. Chủ: TV3.
// props:
//   features: FeatureSpec[]
//   values:   giá trị hiện tại trong form
// Dữ liệu: getEffect(values, vary) -> [{x, prediction_km, pi_low_km, pi_high_km}]
export default function EffectChart({ features, values }) {
  // TODO(TV3):
  // - select chọn biến `vary` (mặc định pin)
  // - Recharts: LineChart cho biến số (đường dự đoán + vùng khoảng dự báo bằng Area),
  //   BarChart cho biến phân loại
  // - đánh dấu giá trị hiện tại của người dùng bằng ReferenceLine
  return <p className="placeholder">TODO(TV3): biểu đồ ảnh hưởng của biến ({features.length} biến)</p>;
}
