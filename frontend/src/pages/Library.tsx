import { useEffect, useState } from "react";
import { apiGet } from "../api";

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

  return (
    <main>
      <h1>Paper library</h1>
      <p>{message}</p>
      <ul>
        {papers.map((paper) => (
          <li key={paper.id}>
            <strong>{paper.title}</strong> {paper.year && `(${paper.year})`}
            <br />
            {paper.authors}
          </li>
        ))}
      </ul>
    </main>
  );
}

export default Library;