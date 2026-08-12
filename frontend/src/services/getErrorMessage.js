/**
 * Backend har doim FastAPI HTTPException orqali { detail: "..." } qaytaradi.
 * Buni tushunarli xabarga aylantiradi, aks holda umumiy xabar beradi.
 */
function getErrorMessage(error, fallback) {
  const detail = error?.response?.data?.detail;

  if (typeof detail === "string") {
    return detail;
  }

  if (!error?.response) {
    return "Backend serveriga ulanib bo'lmadi. Server ishga tushirilganini tekshiring.";
  }

  return fallback;
}

export default getErrorMessage;
