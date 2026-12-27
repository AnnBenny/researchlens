import { useState } from "react";
import type { SubmitEvent } from "react";
import { apiAsk } from "../api";

type Source = {
  number: number; title: string; heading: string;
  page_start: number; page_end: number;
};

function Ask() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState<Source[]>([]);
  const [busy, setBusy] = useState(false);

  async function handleSubmit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusy(true);
    setAnswer("");
    setSources([]);
    try {
      const data = await apiAsk(question);
      setAnswer(data.answer);
      setSources(data.sources);
    } catch (error) {
      setAnswer((error as Error).message);
    }
    setBusy(false);
  }

  return (
    <main>
      <h1>Ask your papers</h1>
      <form onSubmit={handleSubmit}>
        <input type="search" placeholder="Ask a question" required minLength={3}
          maxLength={500} value={question}
          onChange={(e) => setQuestion(e.target.value)} />{" "}
        <button type="submit" disabled={busy}>{busy ? "Thinking..." : "Ask"}</button>
      </form>
      <p>{answer}</p>
      <ul>
        {sources.map((s) => (
          <li key={s.number}>
            [{s.number}] <strong>{s.title}</strong>
            <br />
            {s.heading} (pages {s.page_start}-{s.page_end})
          </li>
        ))}
      </ul>
    </main>
  );
}

export default Ask;