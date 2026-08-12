import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import api from "../services/api";
import FeatureCard from "../components/FeatureCard";

function Home() {
  const [documentCount, setDocumentCount] = useState(null);

  useEffect(() => {
    let cancelled = false;

    api
      .get("/documents")
      .then((response) => {
        if (cancelled) return;

        const uniqueFiles = new Set(
          response.data.map((doc) => doc.payload?.metadata?.file_name)
        );

        setDocumentCount(uniqueFiles.size);
      })
      .catch(() => {
        // Statistika ixtiyoriy — backend hozircha ishlamasa ham
        // bosh sahifa ko'rsatilaveradi, faqat son "—" bo'lib qoladi.
      });

    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <div className="min-h-screen pt-28 bg-gradient-to-br from-slate-950 via-slate-900 to-black text-white">

      <section className="mx-auto max-w-7xl px-8 py-16">

        <div className="text-center">

          <span className="inline-block rounded-full border border-blue-500/40 bg-blue-500/10 px-6 py-2 text-sm text-blue-400">
            🚀 AI Powered Enterprise Search
          </span>

          <h1 className="mt-8 text-6xl font-extrabold leading-tight">
            Search Your Documents
            <br />
            Using Artificial Intelligence
          </h1>

          <p className="mx-auto mt-8 max-w-3xl text-xl leading-9 text-slate-400">
            Upload PDFs, Word documents and text files.
            Search semantically using Vector Embeddings,
            then ask AI questions about your data.
          </p>

          <div className="mt-12 flex flex-wrap justify-center gap-6">

            <Link to="/upload">
              <button className="rounded-xl bg-blue-600 px-8 py-4 text-lg font-semibold transition duration-300 hover:scale-105 hover:bg-blue-500">
                📄 Upload Documents
              </button>
            </Link>

            <Link to="/chat">
              <button className="rounded-xl border border-slate-700 px-8 py-4 text-lg font-semibold transition duration-300 hover:scale-105 hover:border-blue-500 hover:bg-slate-900">
                🤖 AI Chat
              </button>
            </Link>

          </div>

        </div>

        {/* Stats */}

        <div className="mt-20 grid grid-cols-1 gap-6 md:grid-cols-3">

          <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-8 text-center">
            <h2 className="text-4xl font-bold text-blue-400">
              {documentCount === null ? "—" : documentCount}
            </h2>
            <p className="mt-2 text-slate-400">
              Indexed Documents
            </p>
          </div>

          <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-8 text-center">
            <h2 className="text-4xl font-bold text-green-400">
              Hybrid
            </h2>
            <p className="mt-2 text-slate-400">
              Semantic + Keyword Search
            </p>
          </div>

          <div className="rounded-2xl border border-slate-800 bg-slate-900/60 p-8 text-center">
            <h2 className="text-4xl font-bold text-purple-400">
              Real-time
            </h2>
            <p className="mt-2 text-slate-400">
              AI Response
            </p>
          </div>

        </div>

        {/* Feature Cards */}

        <div className="mt-20 grid gap-8 md:grid-cols-3">

          <Link to="/upload">
            <FeatureCard
              icon="📄"
              title="Upload"
              description="Upload PDF, DOCX, Excel and TXT documents."
              color="hover:border-blue-500"
            />
          </Link>

          <Link to="/search">
            <FeatureCard
              icon="🔍"
              title="Semantic Search"
              description="Find information instantly using AI vector search."
              color="hover:border-green-500"
            />
          </Link>

          <Link to="/chat">
            <FeatureCard
              icon="🤖"
              title="AI Assistant"
              description="Ask questions and receive intelligent answers from your documents."
              color="hover:border-purple-500"
            />
          </Link>

        </div>

      </section>

    </div>
  );
}

export default Home;