import { useState } from "react";

const papers = [
  { id: 1, title: "Paper A", objective: "Objective A", method: "Method A", findings: "Findings A", limitations: "Limits A" },
  { id: 2, title: "Paper B", objective: "Objective B", method: "Method B", findings: "Findings B", limitations: "Limits B" },
  { id: 3, title: "Paper C", objective: "Objective C", method: "Method C", findings: "Findings C", limitations: "Limits C" },
];

const rows = ["objective", "method", "findings", "limitations"] as const;

function Compare() {
  const [selected, setSelected] = useState<number[]>([]);
  const chosen = papers.filter((p) => selected.includes(p.id));

  function toggle(id: number) {
    if (selected.includes(id)) {
      setSelected(selected.filter((x) => x !== id));
    } else if (selected.length < 4) {
      setSelected([...selected, id]);
    }
  }

  return (
    <main>
      <h1>Compare papers</h1>
      {papers.map((p) => (
        <label key={p.id}>
          <input type="checkbox" checked={selected.includes(p.id)}
            onChange={() => toggle(p.id)} /> {p.title}{" "}
        </label>
      ))}

      {chosen.length < 2 ? (
        <p>Select at least two papers.</p>
      ) : (
        <table border={1} cellPadding={8}>
          <thead>
            <tr>
              <th></th>
              {chosen.map((p) => <th key={p.id}>{p.title}</th>)}
            </tr>
          </thead>
          <tbody>
            {rows.map((row) => (
              <tr key={row}>
                <th>{row}</th>
                {chosen.map((p) => <td key={p.id}>{p[row]}</td>)}
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </main>
  );
}

export default Compare;