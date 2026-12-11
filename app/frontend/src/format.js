const numbers = new Intl.NumberFormat("vi-VN", { maximumFractionDigits: 2, useGrouping: false });
const whole = new Intl.NumberFormat("vi-VN", { maximumFractionDigits: 0, useGrouping: false });

export const number = (value) => numbers.format(value);
export const km = (value) => whole.format(value);

const levelLabels = {
  AWD: "Hai cầu (AWD)",
  FWD: "Cầu trước (FWD)",
  RWD: "Cầu sau (RWD)",
  "Small Passenger Van": "Van chở khách cỡ nhỏ",
  "Station/Estate": "Wagon",
};

export const levelLabel = (value) => levelLabels[value] ?? value;
export const featureLabel = (feature) => feature.unit ? `${feature.label} (${feature.unit})` : feature.label;

export function parseNumeric(value) {
  const text = String(value ?? "").trim();
  if (!/^[+-]?(?:\d+(?:[.,]\d+)?|[.,]\d+)$/.test(text)) return NaN;
  return Number(text.replace(",", "."));
}
