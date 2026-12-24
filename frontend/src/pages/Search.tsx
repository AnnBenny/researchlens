import { useState } from "react";

const titles: string[] = [
  "Attention Is All You Need",
  "Passage Re-ranking with BERT",
  "Dense Passage Retrieval",
];

function Search() {
  const [query, setQuery] = useState("");

  const results = titles.filter((title) =>
    title.toLowerCase().includes(query.toLowerCase())
  );

  return (
    <main>
      <h1>Search papers</h1>
      <input type="search" placeholder="Search by title"
        value={query} onChange={(e) => setQuery(e.target.value)} />
      <p>{results.length} result(s)</p>
      <ul>
        {results.map((title) => (
          <li key={title}>{title}</li>
        ))}
      </ul>
    </main>
  );
}

export default Search;