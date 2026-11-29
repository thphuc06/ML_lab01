// Gọi backend FastAPI (app/backend/main.py). Kiểu dữ liệu xem app/backend/schemas.py.

async function request(path, options = {}) {
  const res = await fetch(`/api${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    const body = await res.json().catch(() => ({}));
    throw new Error(body.detail ?? `${res.status} ${res.statusText}`);
  }
  return res.json();
}

export const getHealth = () => request("/health");

/** @returns {Promise<{model, formula, features: FeatureSpec[], cv: {r2, rmse, mae}}>} */
export const getMeta = () => request("/meta");

/** @returns {Promise<{prediction_km, pi_low_km, pi_high_km, warnings: string[]}>} */
export const predict = (features) =>
  request("/predict", { method: "POST", body: JSON.stringify({ features }) });

/** @returns {Promise<Array<{x, prediction_km, pi_low_km, pi_high_km}>>} */
export const getEffect = (features, vary, nPoints = 30) =>
  request("/effect", {
    method: "POST",
    body: JSON.stringify({ features, vary, n_points: nPoints }),
  });

/** @returns {Promise<Array<{x, y, label}>>} */
export const getData = (x) => request(`/data?x=${encodeURIComponent(x)}`);
