import { Link, useLocation } from "react-router-dom";
import { Search } from "lucide-react";

function Navbar() {
  const location = useLocation();

  const navItems = [
    { name: "Home", path: "/" },
    { name: "Upload", path: "/upload" },
    { name: "Search", path: "/search" },
    { name: "AI Chat", path: "/chat" },
    { name: "Documents", path: "/documents" },
  ];

  return (
    <header className="fixed top-0 left-0 right-0 z-50 border-b border-white/10 bg-slate-950/70 backdrop-blur-xl">

      <div className="mx-auto flex h-20 max-w-7xl items-center justify-between px-8">

        <Link
          to="/"
          className="flex items-center gap-3"
        >
          <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-blue-600 shadow-lg shadow-blue-600/30">
            <Search size={22} className="text-white" />
          </div>

          <div>
            <h1 className="text-xl font-bold text-white">
              Enterprise AI Search
            </h1>

            <p className="text-xs text-slate-400">
              Semantic Document Intelligence
            </p>
          </div>
        </Link>

        <nav className="flex items-center gap-2">

          {navItems.map((item) => (

            <Link
              key={item.path}
              to={item.path}
              className={`rounded-xl px-5 py-2 text-sm font-medium transition-all duration-300
                ${
                  location.pathname === item.path
                    ? "bg-blue-600 text-white shadow-lg shadow-blue-600/30"
                    : "text-slate-300 hover:bg-white/5 hover:text-white"
                }`}
            >
              {item.name}
            </Link>

          ))}

        </nav>

      </div>

    </header>
  );
}

export default Navbar;