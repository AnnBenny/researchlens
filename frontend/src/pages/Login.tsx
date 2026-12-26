import { useState } from "react";
import type { SubmitEvent } from "react";
import { useNavigate } from "react-router";
import { apiPost } from "../api";

function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [message, setMessage] = useState("");
  const navigate = useNavigate();

  async function handleSubmit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault();
    try {
      const data = await apiPost("/auth/login", { email, password });
      localStorage.setItem("token", data.access_token);
      navigate("/library");
    } catch (error) {
      setMessage((error as Error).message);
    }
  }

  return (
    <main>
      <h1>Log in</h1>
      <form onSubmit={handleSubmit}>
        <p>
          <input type="email" placeholder="Email" required
            value={email} onChange={(e) => setEmail(e.target.value)} />
        </p>
        <p>
          <input type="password" placeholder="Password" required
            value={password} onChange={(e) => setPassword(e.target.value)} />
        </p>
        <button type="submit">Log in</button>
      </form>
      <p>{message}</p>
    </main>
  );
}

export default Login;