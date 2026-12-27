export async function apiPost(path: string, body: object) {
  const response = await fetch(`/api${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    throw new Error(typeof data.detail === "string" ? data.detail : "Request failed");
  }
  return data;
}

export async function apiGet(path: string) {
  const token = localStorage.getItem("token");
  const response = await fetch(`/api${path}`, {
    headers: { Authorization: `Bearer ${token}` },
  });
  if (!response.ok) {
    throw new Error(response.status === 401 ? "Please log in again." : "Request failed");
  }
  return response.json();
}

export async function apiUpload(path: string, file: File) {
  const form = new FormData();
  form.append("file", file);
  const response = await fetch(`/api${path}`, {
    method: "POST",
    headers: { Authorization: `Bearer ${localStorage.getItem("token")}` },
    body: form,
  });
  if (!response.ok) {
    const data = await response.json().catch(() => ({}));
    throw new Error(response.status === 401 ? "Please log in again."
      : typeof data.detail === "string" ? data.detail : "Upload failed");
  }
  return response.json();
}

export async function apiDelete(path: string) {
  const response = await fetch(`/api${path}`, {
    method: "DELETE",
    headers: { Authorization: `Bearer ${localStorage.getItem("token")}` },
  });
  if (!response.ok) {
    throw new Error(response.status === 401 ? "Please log in again." : "Delete failed");
  }
}

export async function apiAsk(question: string) {
  const response = await fetch("/api/ask", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${localStorage.getItem("token")}`,
    },
    body: JSON.stringify({ question }),
  });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    throw new Error(response.status === 401 ? "Please log in again."
      : typeof data.detail === "string" ? data.detail : "Request failed");
  }
  return data;
}