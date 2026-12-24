type Paper = {
  id: number;
  title: string;
  year: number;
};

const papers: Paper[] = [
  { id: 1, title: "Attention Is All You Need", year: 2017 },
  { id: 2, title: "Passage Re-ranking with BERT", year: 2019 },
  { id: 3, title: "Dense Passage Retrieval", year: 2020 },
];

function Library() {
  return (
    <main>
      <h1>Paper library</h1>
      <ul>
        {papers.map((paper) => (
          <li key={paper.id}>
            {paper.title} ({paper.year})
          </li>
        ))}
      </ul>
    </main>
  );
}

export default Library;