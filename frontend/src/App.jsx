import { BrowserRouter, Routes, Route } from "react-router-dom";
import { Toaster } from "react-hot-toast";

import Background from "./components/Background";
import Navbar from "./components/Navbar";
import ErrorBoundary from "./components/ErrorBoundary";

import Home from "./pages/Home";
import Upload from "./pages/Upload";
import Search from "./pages/Search";
import Chat from "./pages/Chat";
import Documents from "./pages/Documents";

function App() {
  return (
    <ErrorBoundary>
      <BrowserRouter>

        <Toaster
          position="top-center"
          toastOptions={{
            style: {
              background: "#1e293b",
              color: "#fff",
              border: "1px solid #334155",
            },
          }}
        />

        <Background />

        <Navbar />

        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/upload" element={<Upload />} />
          <Route path="/search" element={<Search />} />
          <Route path="/chat" element={<Chat />} />
          <Route path="/documents" element={<Documents />} />
        </Routes>

      </BrowserRouter>
    </ErrorBoundary>
  );
}

export default App;