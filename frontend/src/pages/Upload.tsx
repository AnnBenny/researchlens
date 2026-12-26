import { useState } from "react";
import type { ChangeEvent } from "react";
import { apiUpload } from "../api";

function Upload() {
  const [files, setFiles] = useState<File[]>([]);
  const [status, setStatus] = useState("Choose a PDF, then click Upload.");

  function handleChange(event: ChangeEvent<HTMLInputElement>) {
    setFiles(Array.from(event.target.files ?? []));
    setStatus("File chosen. Now click Upload.");
  }

  async function handleUpload() {
    if (files.length === 0) {
      setStatus("No file chosen.");
      return;
    }
    const results: string[] = [];
    for (const file of files) {
      setStatus(`Uploading ${file.name}...`);
      try {
        const paper = await apiUpload("/papers", file);
        results.push(`Uploaded: ${paper.title}`);
      } catch (error) {
        results.push(`${file.name}: ${(error as Error).message}`);
      }
    }
    setStatus(results.join(" | "));
  }

  return (
    <main>
      <h1>Upload papers</h1>
      <input type="file" accept="application/pdf" multiple onChange={handleChange} />{" "}
      <button type="button" onClick={handleUpload}>Upload</button>
      <p>{status}</p>
    </main>
  );
}

export default Upload;
