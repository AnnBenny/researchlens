import { useEffect, useState } from "react";
import { apiGet } from "../api";

type Paper = { id: number; title: string };
type Field = { text: string; heading: string; page_start: number; page_end: number } | null;
type Comparison = Paper & {
  objective: Field; method: Field; findings: Field; limitations: Field;
};

const rows = ["objective", "method", "findings", "limitations"] as const;

function Compare() {
  const [papers, setPapers] = useState<Paper[]>([]);
  const [selected, setSelected] = useState<number[]>([]);
  const [results, setResults] = useState<Comparison[]>([]);
  const [message, setMessage] = useState("");

  useEffect(() => {
    apiGet("/papers")
      .then(setPapers)
      .catch((error: Error) => setMessage(error.message));
  }, []);

  function toggle(id: number) {
    setResults([]);
    if (selected.includes(id)) {
      setSelected(selected.filter((x) => x !== id));
    } else if (selected.length < 4) {
      setSelected([...selected, id]);
    }
  }

  async function handleCompare() {
    setMessage("");
    try {
      const params = selected.map((id) => `ids=${id}`).join("&");
      setResults(await apiGet(`/compare?${params}`));
    } catch (error) {
      setMessage((error as Error).message);
    }
  }

  return (
    <main>
      <h1>Compare papers</h1>
      <p>Select two to four papers.</p>
      {papers.map((p) => (
        <p key={p.id}>
          <label>
            <input type="checkbox" checked={selected.includes(p.id)}
              onChange={() => toggle(p.id)} /> {p.title}
          </label>
        </p>
      ))}
      <button onClick={handleCompare} disabled={selected.length < 2}>Compare</button>
      <p>{message}</p>

      {results.length > 0 && (
        <table>
          <thead>
            <tr>
              <th></th>
              {results.map((p) => <th key={p.id}>{p.title}</th>)}
            </tr>
          </thead>
          <tbody>
            {rows.map((row) => (
              <tr key={row}>
                <th>{row}</th>
                {results.map((p) => {
                  const field = p[row];
                  return (
                    <td key={p.id}>
                      {field ? (
                        <>
                          {field.text}
                          <br />
                          <small>{field.heading}, pages {field.page_start}-{field.page_end}</small>
                        </>
                      ) : "Not found"}
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </main>
  );
}

export default Compare;