import { NavLink, useLocation, useNavigate } from "react-router";
import { isLoggedIn } from "../auth";

function Navbar() {
  useLocation(); // redraw the menu when the page changes
  const navigate = useNavigate();

  function logout() {
    localStorage.removeItem("token");
    navigate("/login");
  }

  return (
    <nav>
      <div className="brand">ResearchLens</div>
      {isLoggedIn() ? (
        <>
          <NavLink to="/upload">Upload</NavLink>
          <NavLink to="/search">Search</NavLink>
          <NavLink to="/ask">Ask</NavLink>
          <NavLink to="/library">Library</NavLink>
          <NavLink to="/compare">Compare</NavLink>
          <NavLink to="/analytics">Analytics</NavLink>
          <button className="bottom" onClick={logout}>Log out</button>
        </>
      ) : (
        <>
      <NavLink to="/">Dashboard</NavLink>
      <NavLink to="/login" className="bottom">Log in</NavLink>
      </>
      )}
    </nav>
  );
}

export default Navbar;