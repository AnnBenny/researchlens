import { useState } from "react";
import type { SubmitEvent } from "react";
import { Link } from "react-router";

function Register() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [message, setMessage] = useState("");

  function handleSubmit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault();
    if (password !== confirm) {
      setMessage("Passwords do not match.");
      return;
    }
    setMessage("Registration will work once the backend is built.");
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