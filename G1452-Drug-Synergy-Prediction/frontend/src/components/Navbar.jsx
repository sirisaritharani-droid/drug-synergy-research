import { Link, NavLink } from "react-router-dom";
import { Dna } from "lucide-react";

function Navbar() {
  return (
    <nav className="navbar">
      <Link to="/" className="logo">
        <Dna size={28} />
        <span>OncoSynergy</span>
      </Link>

      <div className="nav-links">
        <NavLink to="/">Home</NavLink>
        <NavLink to="/predict">Predict</NavLink>
        <NavLink to="/results">Results</NavLink>
        <NavLink to="/explainability">Explainability</NavLink>
        <NavLink to="/about">About</NavLink>
      </div>
    </nav>
  );
}

export default Navbar;