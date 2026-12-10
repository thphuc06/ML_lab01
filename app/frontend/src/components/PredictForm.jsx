import { levelLabel, number } from "../format.js";

export default function PredictForm({ features, values, onChange, errors }) {
  return (
    <div className="form">
      {features.map(({ name, label, kind, min, max, unit, levels }) => {
        const error = errors[name];
        const numeric = kind === "numeric";
        const hasHint = numeric || Boolean(error);
        const props = {
          id: name,
          value: values[name] ?? "",
          onChange: (event) => onChange({ ...values, [name]: event.target.value }),
          "aria-invalid": error ? true : undefined,
          "aria-describedby": hasHint ? `${name}-help` : undefined,
        };
        return (
          <div className="field" key={name}>
            <label htmlFor={name}>{label} {unit && <b>({unit})</b>}</label>
            {numeric ? <input {...props} inputMode="decimal" required /> : (
              <select {...props} required>
                {levels.map((level) => <option key={level} value={level}>{levelLabel(level)}</option>)}
              </select>
            )}
            {hasHint && (
              <small id={`${name}-help`} className={error ? "field-error" : undefined} aria-live="polite">
                {error || `Miền huấn luyện ${number(min)}–${number(max)}`}
              </small>
            )}
          </div>
        );
      })}
    </div>
  );
}
