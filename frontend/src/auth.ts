export function isLoggedIn() {
  const token = localStorage.getItem("token");
  if (!token) return false;
  try {
    const part = token.split(".")[1].replace(/-/g, "+").replace(/_/g, "/");
    return JSON.parse(atob(part)).exp * 1000 > Date.now();
  } catch {
    return false;
  }
}