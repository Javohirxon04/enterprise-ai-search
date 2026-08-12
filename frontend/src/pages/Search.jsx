import { useState } from "react";
import toast from "react-hot-toast";

import api from "../services/api";
import getErrorMessage from "../services/getErrorMessage";

const DEPARTMENTS = [
  { value: "", label: "Barcha bo'limlar" },
  { value: "hr", label: "HR" },
  { value: "finance", label: "Moliya" },
  { value: "engineering", label: "Muhandislik" },
  { value: "sales", label: "Sotuv" },
];

function Search() {
  const [query, setQuery] = useState("");
  const [department, setDepartment] = useState("");
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [searched, setSearched] = useState(false);

  const searchDocuments = async () => {
    if (!query.trim()) {
      toast.error("Qidiruv so'rovini kiriting.");
      return;
    }

    try {
      setLoading(true);

      const response = await api.post("/search", {
        query,
        limit: 5,
        department: department || null,
      });

      setResults(response.data);
      setSearched(true);
    } catch (error) {
      toast.error(getErrorMessage(error, "Qidiruvda xatolik yuz berdi."));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white px-8 py-20">

      <div className="mx-auto max-w-5xl">

        <h1 className="text-5xl font-bold mb-3">
          Search Documents
        </h1>

        <p className="text-slate-400 mb-10">
          Semantic AI Search powered by Vector Embeddings
        </p>

        <div className="flex flex-col gap-4 sm:flex-row">

          <input
            className="flex-1 rounded-xl bg-slate-900 border border-slate-700 px-5 py-4 outline-none focus:border-blue-500"
            placeholder="Search anything..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && searchDocuments()}
          />

          <select
            value={department}
            onChange={(e) => setDepartment(e.target.value)}
            className="rounded-xl bg-slate-900 border border-slate-700 px-4 py-4 text-slate-200"
          >
            {DEPARTMENTS.map((option) => (
              <option key={option.value} value={option.value}>
                {option.label}
              </option>
            ))}
          </select>

          <button
            onClick={searchDocuments}
            disabled={loading}
            className="rounded-xl bg-blue-600 px-8 font-semibold hover:bg-blue-500 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {loading ? "Searching..." : "Search"}
          </button>

        </div>

        <div className="mt-12 space-y-6">

          {searched && !loading && results.length === 0 && (
            <p className="text-center text-slate-500">
              Hech narsa topilmadi. Boshqa so'z bilan urinib ko'ring.
            </p>
          )}

          {results.map((item, index) => (

            <div
              key={index}
              className="rounded-2xl border border-slate-800 bg-slate-900 p-6"
            >

              <h3 className="text-xl font-bold text-blue-400">
                {item.metadata.file_name}
              </h3>

              <p className="mt-4 text-slate-300 whitespace-pre-line">
                {item.content}
              </p>

              <p className="mt-4 text-green-400">
                Score: {item.score.toFixed(3)}
              </p>

            </div>

          ))}

        </div>

      </div>

    </div>
  );
}

export default Search;
