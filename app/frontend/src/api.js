async function request(path, options = {}) {
  let response;
  try {
    response = await fetch(`/api${path}`, options);
  } catch (error) {
    if (error.name === "AbortError") throw error;
    throw new Error("Không kết nối được với máy chủ. Vui lòng thử lại.");
  }
  const body = await response.json().catch(() => null);
  if (response.ok && body !== null) return body;
  if (Array.isArray(body?.detail)) {
    const error = new Error("Kiểm tra các thông số đã nhập.");
    error.fields = Object.fromEntries(
      body.detail.filter(({ loc }) => Array.isArray(loc) && loc[1] === "features" && loc.length === 3)
        .map(({ loc, type, msg }) => [loc[2], type === "value_error" ? msg : "Giá trị không hợp lệ."])
    );
    throw error;
  }
  throw new Error(typeof body?.detail === "string"
    ? body.detail : "Máy chủ chưa trả được dữ liệu. Vui lòng thử lại.");
}

function post(path, data, signal) {
  return request(path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
    signal,
  });
}

export const getMeta = (signal) => request("/meta", { signal });
export const predict = (features, signal) => post("/predict", { features }, signal);
export const getEffect = (features, vary, signal) => post("/effect", { features, vary }, signal);
export const getData = (x, signal) => request(`/data?x=${encodeURIComponent(x)}`, { signal });
