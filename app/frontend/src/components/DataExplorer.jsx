// Biểu đồ xu hướng trong dữ liệu thật: range_km theo một biến. Chủ: TV3.
// props: features: FeatureSpec[]
// Dữ liệu: getData(x) -> [{x, y, label}]
export default function DataExplorer({ features }) {
  // TODO(TV3):
  // - select chọn biến trục x
  // - Recharts ScatterChart (biến số) hoặc box/bar theo nhóm (biến phân loại)
  // - tooltip hiện tên xe; có thể vẽ thêm điểm của xe người dùng đang nhập
  return <p className="placeholder">TODO(TV3): scatter range_km theo biến ({features.length} biến)</p>;
}
