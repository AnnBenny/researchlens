import { useEffect, useState } from "react";
import { apiDelete, apiGet } from "../api";

type Paper = {
  id: number;
  title: string;
  authors: string | null;
  year: number | null;
};

function Library() {
  const [papers, setPapers] = useState<Paper[]>([]);
  const [message, setMessage] = useState("Loading...");

  useEffect(() => {
    apiGet("/papers")
      .then((data: Paper[]) => {
        setPapers(data);
        setMessage(data.length ? "" : "No papers yet.");
      })
      .catch((error: Error) => setMessage(error.message));
  }, []);

    async function handleDelete(paper: Paper) {
    if (!window.confirm(`Delete "${paper.title}"?`)) return;
    try {
      await apiDelete(`/papers/${paper.id}`);
      setPapers((old) => old.filter((p) => p.id !== paper.id));
    } catch (error) {
      setMessage((error as Error).message);
    }
  }

  return (
    <main>
      <h1>Paper library</h1>
      <p>{message}</p>
      <ul>
        {papers.map((paper) => (
          <li key={paper.id} className="paper">
          <button
            className="delete-icon"
            onClick={() => handleDelete(paper)}
            aria-label={`Delete ${paper.title}`}
            title="Delete"
          >
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none"
              stroke="currentColor" strokeWidth="2" strokeLinecap="round">
              <path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14M10 10v6M14 10v6" />
            </svg>
          </button>
          <strong>{paper.title}</strong> {paper.year && `(${paper.year})`}
          <br />
          {paper.authors}
          <br />
          <small>ID {paper.id}</small>
        </li>
        ))}
      </ul>
    </main>
  );
}

export default Library;