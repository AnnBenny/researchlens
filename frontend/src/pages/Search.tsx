import { useState } from "react";
import type { SubmitEvent } from "react";
import { apiGet } from "../api";

type Result = {
  title: string;
  heading: string;
  page_start: number;
  page_end: number;
  snippet: string;
};

function Search() {
  const [query, setQuery] = useState("");
  const [method, setMethod] = useState("hybrid");
  const [results, setResults] = useState<Result[]>([]);
  const [message, setMessage] = useState("");

  async function handleSubmit(event: SubmitEvent<HTMLFormElement>) {
    event.preventDefault();
    setMessage("Searching...");
    setResults([]);
    try {
      const params = new URLSearchParams({ q: query, method });
      const data: Result[] = await apiGet(`/search?${params}`);
      setResults(data);
      setMessage(data.length ? `${data.length} result(s)` : "No matches.");
    } catch (error) {
      setMessage((error as Error).message);
    }
  }

  return (
    <main>
      <h1>Search papers</h1>
      <form onSubmit={handleSubmit}>
        <input type="search" placeholder="Search inside your papers" required
          value={query} onChange={(e) => setQuery(e.target.value)} />{" "}
        <select value={method} onChange={(e) => setMethod(e.target.value)}>
          <option value="hybrid">Hybrid</option>
          <option value="bm25">BM25</option>
          <option value="tfidf">TF-IDF</option>
        </select>{" "}
        <button type="submit">Search</button>
      </form>
      <p>{message}</p>
      <ul>
        {results.map((r, index) => (
          <li key={index}>
            <strong>{r.title}</strong>
            <br />
            {r.heading} (pages {r.page_start}-{r.page_end})
            <p>{r.snippet}...</p>
          </li>
        ))}
      </ul>
    </main>
  );
}

export default Search;