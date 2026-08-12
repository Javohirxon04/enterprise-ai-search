import { useState } from "react";
import toast from "react-hot-toast";

import api from "../services/api";
import getErrorMessage from "../services/getErrorMessage";

const DEPARTMENTS = [
  { value: "", label: "Umumiy (bo'lim tanlanmagan)" },
  { value: "hr", label: "HR" },
  { value: "finance", label: "Moliya" },
  { value: "engineering", label: "Muhandislik" },
  { value: "sales", label: "Sotuv" },
];

function Upload() {
  const [file, setFile] = useState(null);
  const [department, setDepartment] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);

  const uploadFile = async () => {
    if (!file) {
      toast.error("Avval faylni tanlang.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    if (department) {
      formData.append("department", department);
    }

    try {
      setLoading(true);
      setResult(null);

      const response = await api.post("/upload", formData);

      setResult(response.data);
      toast.success(response.data.message);
      setFile(null);
    } catch (error) {
      toast.error(getErrorMessage(error, "Faylni yuklashda xatolik yuz berdi."));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white flex justify-center items-center px-6">

      <div className="w-full max-w-3xl rounded-3xl bg-slate-900 p-10 border border-slate-700">

        <h1 className="text-4xl font-bold mb-3 text-center">
          Upload Documents
        </h1>

        <p className="text-center text-slate-400 mb-8">
          Upload PDF, DOCX, XLSX or TXT files
        </p>

        <input
          type="file"
          accept=".pdf,.txt,.xlsx,.docx"
          className="w-full rounded-lg border border-slate-700 bg-slate-800 p-3 mb-4"
          onChange={(e) => setFile(e.target.files[0] ?? null)}
        />

        <label className="mb-1 block text-sm text-slate-400">
          Bo'lim (ixtiyoriy)
        </label>

        <select
          value={department}
          onChange={(e) => setDepartment(e.target.value)}
          className="w-full rounded-lg border border-slate-700 bg-slate-800 p-3 mb-6 text-slate-200"
        >
          {DEPARTMENTS.map((option) => (
            <option key={option.value} value={option.value}>
              {option.label}
            </option>
          ))}
        </select>

        <button
          onClick={uploadFile}
          disabled={loading}
          className="w-full rounded-xl bg-blue-600 py-4 text-lg font-bold hover:bg-blue-500 transition disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? "Uploading..." : "Upload File"}
        </button>

        {result && (
          <div className="mt-6 rounded-xl bg-slate-800 p-4 text-center text-green-400">
            {result.message} ({result.chunks} bo'lak indekslandi, bo'lim: {result.department})
          </div>
        )}

      </div>

    </div>
  );
}

export default Upload;
