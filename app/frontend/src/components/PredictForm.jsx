// Form nhập thông số xe. Chủ: TV3.
// props:
//   features: FeatureSpec[] từ /api/meta (name, label, kind, unit, min, max, default, levels)
//   values:   {tên biến: giá trị}
//   onChange: (values mới) => void
export default function PredictForm({ features, values, onChange }) {
  if (!features.length) {
    return <p className="placeholder">Đang chờ /api/meta…</p>;
  }

  // TODO(TV3): mỗi biến số một slider + ô số (giới hạn theo min/max, cho phép vượt để thử ngoại suy),
  // mỗi biến phân loại một select theo levels. Gọi onChange({...values, [name]: value}).
  return (
    <div className="form">
      {features.map((f) => (
        <label key={f.name} className="field">
          <span>
            {f.label} {f.unit && <small>({f.unit})</small>}
          </span>
          <span className="placeholder">TODO</span>
        </label>
      ))}
    </div>
  );
}
