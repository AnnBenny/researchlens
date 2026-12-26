import { useEffect, useState } from "react";
import {
  Bar, BarChart, CartesianGrid, Legend, ResponsiveContainer, Tooltip, XAxis, YAxis,
} from "recharts";
import { apiGet } from "../api";

type Data = {
  by_year: { year: number; papers: number }[];
  keywords: { word: string; count: number }[];
  trends: Record<string, number>[];
};

const colors = ["#7c3aed", "#db2777", "#0d9488"];

function Analytics() {
  const [data, setData] = useState<Data | null>(null);
  const [message, setMessage] = useState("Loading...");

  useEffect(() => {
    apiGet("/analytics")
      .then((result: Data) => {
        setData(result);
        setMessage(result.keywords.length ? "" : "Upload a paper to see analytics.");
      })
      .catch((error: Error) => setMessage(error.message));
  }, []);

  const words = Object.keys(data?.trends[0] ?? {}).filter((key) => key !== "year");

  return (
    <main>
      <h1>Analytics</h1>
      <p>{message}</p>

      {data && data.keywords.length > 0 && (
        <>
          <h2>Papers by publication year</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={data.by_year}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="year" />
              <YAxis allowDecimals={false} />
              <Tooltip />
              <Bar dataKey="papers" fill="#7c3aed" />
            </BarChart>
          </ResponsiveContainer>

          <h2>Most frequent keywords</h2>
          <ResponsiveContainer width="100%" height={350}>
            <BarChart data={data.keywords} layout="vertical">
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis type="number" allowDecimals={false} />
              <YAxis type="category" dataKey="word" width={100} />
              <Tooltip />
              <Bar dataKey="count" fill="#db2777" />
            </BarChart>
          </ResponsiveContainer>

          <h2>Keyword use per 1,000 words, by year</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={data.trends}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="year" />
              <YAxis />
              <Tooltip />
              <Legend />
              {words.map((word, i) => (
                <Bar key={word} dataKey={word} fill={colors[i]} />
              ))}
            </BarChart>
          </ResponsiveContainer>
        </>
      )}
    </main>
  );
}

export default Analytics;