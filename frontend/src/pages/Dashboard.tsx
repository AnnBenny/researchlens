import { Navigate } from "react-router";
import { isLoggedIn } from "../auth";
import Register from "./Register";

function Dashboard() {
  return isLoggedIn() ? <Navigate to="/upload" replace /> : <Register />;
}

export default Dashboard;