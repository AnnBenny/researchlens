import { Link } from "react-router";

function Dashboard() {
  const appName: string = "ResearchLens";

  return (
    <main>
      <h1>{appName}</h1>
      <p>Discover and analyse research papers.</p>
      <p>
  <Link to="/register">Register</Link> | <Link to="/login">Log in</Link>
    </p>
    </main>
  );
}

export default Dashboard;