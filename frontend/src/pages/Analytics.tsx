import {
  Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis,
} from "recharts";

const byYear = [
  { year: 2017, papers: 1 },
  { year: 2019, papers: 2 },
  { year: 2020, papers: 3 },
  { year: 2021, papers: 1 },
];

const keywords = [
  { word: "retrieval", count: 12 },
  { word: "ranking", count: 9 },
  { word: "attention", count: 7 },
  { word: "dataset", count: 5 },
];

function Analytics() {
  return (
    <main>
      <h1>Analytics</h1>

      <h2>Papers by publication year</h2>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={byYear}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="year" />
          <YAxis allowDecimals={false} />
          <Tooltip />
          <Bar dataKey="papers" fill="#2563eb" />
        </BarChart>
      </ResponsiveContainer>

      <h2>Most frequent keywords</h2>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={keywords} layout="vertical">
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis type="number" allowDecimals={false} />
          <YAxis type="category" dataKey="word" width={100} />
          <Tooltip />
          <Bar dataKey="count" fill="#16a34a" />
        </BarChart>
      </ResponsiveContainer>
    </main>
  );
}

export default Analytics;