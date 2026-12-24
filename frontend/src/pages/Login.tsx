import { useState } from "react";
import type { FormEvent } from "react";

function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [message, setMessage] = useState("");

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setMessage("Login will work once the backend is built.");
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