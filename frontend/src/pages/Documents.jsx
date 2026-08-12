import { useEffect, useState } from "react";
import toast from "react-hot-toast";

import api from "../services/api";
import getErrorMessage from "../services/getErrorMessage";

function groupByFileName(records) {
  const groups = new Map();

  for (const record of records) {
    const fileName = record.payload?.metadata?.file_name ?? "Noma'lum fayl";
    const department = record.payload?.metadata?.department ?? "general";

    if (!groups.has(fileName)) {
      groups.set(fileName, { fileName, department, chunkCount: 0 });
    }

    groups.get(fileName).chunkCount += 1;
  }

  return Array.from(groups.values()).sort((a, b) =>
    a.fileName.localeCompare(b.fileName)
  );
}

function Documents() {
  const [documents, setDocuments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [deletingFile, setDeletingFile] = useState(null);

  const loadDocuments = async () => {
    try {
      setLoading(true);
      const response = await api.get("/documents");
      setDocuments(groupByFileName(response.data));
    } catch (error) {
      toast.error(getErrorMessage(error, "Hujjatlar ro'yxatini olishda xatolik yuz berdi."));
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadDocuments();
  }, []);

  const deleteDocument = async (fileName) => {
    const confirmed = window.confirm(
      `"${fileName}" hujjatini butunlay o'chirmoqchimisiz? Bu amalni orqaga qaytarib bo'lmaydi.`
    );

    if (!confirmed) return;

    try {
      setDeletingFile(fileName);
      await api.delete(`/documents/${encodeURIComponent(fileName)}`);
      toast.success(`"${fileName}" o'chirildi.`);
      setDocuments((prev) => prev.filter((doc) => doc.fileName !== fileName));
    } catch (error) {
      toast.error(getErrorMessage(error, "Hujjatni o'chirishda xatolik yuz berdi."));
    } finally {
      setDeletingFile(null);
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white px-6 pb-10 pt-28 sm:px-10">

      <div className="mx-auto max-w-5xl">

        <h1 className="text-4xl font-bold mb-3">
          Documents
        </h1>

        <p className="text-slate-400 mb-10">
          Yuklangan hujjatlarni boshqaring
        </p>

        {loading && (
          <p className="text-slate-500">Yuklanmoqda...</p>
        )}

        {!loading && documents.length === 0 && (
          <p className="text-slate-500">Hali hech qanday hujjat yuklanmagan.</p>
        )}

        <div className="space-y-4">

          {documents.map((doc) => (
            <div
              key={doc.fileName}
              className="flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-slate-800 bg-slate-900 p-6"
            >
              <div>
                <h3 className="text-lg font-bold text-blue-400">
                  {doc.fileName}
                </h3>

                <p className="mt-1 text-sm text-slate-400">
                  {doc.chunkCount} bo'lak · Bo'lim: {doc.department}
                </p>
              </div>

              <button
                onClick={() => deleteDocument(doc.fileName)}
                disabled={deletingFile === doc.fileName}
                className="rounded-lg border border-red-900 bg-red-950/40 px-4 py-2 text-sm text-red-400 hover:bg-red-950 transition disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {deletingFile === doc.fileName ? "O'chirilmoqda..." : "🗑️ O'chirish"}
              </button>
            </div>
          ))}

        </div>

      </div>

    </div>
  );
}

export default Documents;
