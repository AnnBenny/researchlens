import { Link } from "react-router";

function Dashboard() {
  return (
    <main>
      <h1>Dashboard</h1>
      <p>Discover and analyse research papers.</p>
      <div className="cards">
        <div className="card">Papers<strong>0</strong></div>
        <div className="card">Keywords<strong>0</strong></div>
        <div className="card">Searches<strong>0</strong></div>
      </div>
      <p><Link to="/register">Register</Link> | <Link to="/login">Log in</Link></p>
    </main>
  );
}

export default Dashboard;