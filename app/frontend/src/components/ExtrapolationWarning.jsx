export default function ExtrapolationWarning({ warnings }) {
  if (!warnings.length) return null;
  return (
    <div className="alert warning" role="status">
      <strong>Cảnh báo ngoại suy</strong>
      <ul>{warnings.map((warning) => <li key={warning}>{warning}</li>)}</ul>
    </div>
  );
}
