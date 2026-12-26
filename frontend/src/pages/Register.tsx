import { useState } from "react";
import type { SubmitEvent } from "react";
import { Link, useNavigate } from "react-router";
import { apiPost } from "../api";

function Register() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [message, setMessage] = useState("");

  const navigate = useNavigate()

    async function handleSubmit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault();
    if (password !== confirm) {
      setMessage("Passwords do not match.");
      return;
    }
    try {
      await apiPost("/auth/register", { email, password });
      navigate("/login");
    } catch (error) {
      setMessage((error as Error).message);
    }
  }

  return (
    <main>
      <h1>Register</h1>
      <form onSubmit={handleSubmit}>
        <p><input type="email" placeholder="Email" required
          value={email} onChange={(e) => setEmail(e.target.value)} /></p>
        <p><input type="password" placeholder="Password" required minLength={8}
          value={password} onChange={(e) => setPassword(e.target.value)} /></p>
        <p><input type="password" placeholder="Confirm password" required
          value={confirm} onChange={(e) => setConfirm(e.target.value)} /></p>
        <button type="submit">Register</button>
      </form>
      <p>{message}</p>
      <p>Already registered? <Link to="/login">Log in</Link></p>
    </main>
  );
}

export default Register;