import { Navigate, Outlet, useLocation } from "react-router";
import { isLoggedIn } from "../auth";

function ProtectedRoute() {
  useLocation(); // check again on every page change
  return isLoggedIn() ? <Outlet /> : <Navigate to="/login" replace />;
}

export default ProtectedRoute;