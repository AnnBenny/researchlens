import { useState } from "react";
import type { ChangeEvent } from "react";

function Upload() {
  const [files, setFiles] = useState<File[]>([]);

  function handleChange(event: ChangeEvent<HTMLInputElement>) {
    setFiles(Array.from(event.target.files ?? []));
  }

  return (
    <main>
      <h1>Upload papers</h1>
      <input type="file" accept="application/pdf" multiple onChange={handleChange} />
      <ul>
        {files.map((file) => (
          <li key={file.name}>
            {file.name} ({(file.size / 1024).toFixed(1)} KB)
          </li>
        ))}
      </ul>
    </main>
  );
}

export default Upload;