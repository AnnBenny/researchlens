import { NavLink } from "react-router";

function Navbar() {
  return (
    <nav>
      <div className="brand">ResearchLens</div>
      <NavLink to="/">Dashboard</NavLink>
      <NavLink to="/upload">Upload</NavLink>
      <NavLink to="/search">Search</NavLink>
      <NavLink to="/library">Library</NavLink>
      <NavLink to="/compare">Compare</NavLink>
      <NavLink to="/analytics">Analytics</NavLink>
      <NavLink to="/login" className="bottom">Log in</NavLink>
    </nav>
  );
}

export default Navbar;