import { NavLink } from "react-router";

function Navbar() {
  return (
    <nav>
      <NavLink to="/">Dashboard</NavLink>
      <NavLink to="/upload">Upload</NavLink>
      <NavLink to="/search">Search</NavLink>
      <NavLink to="/library">Library</NavLink>
    <NavLink to="/compare">Compare</NavLink>
    <NavLink to="/analytics">Analytics</NavLink>
    <NavLink to="/login">Login</NavLink>
    </nav>
  );
}

export default Navbar;