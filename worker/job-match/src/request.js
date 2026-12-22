const ORIGINS = ["https://www.wednesdata.com", "https://wednesdata.com"];

export function allowedOrigin(origin) {
  return ORIGINS.includes(origin) ? origin : null;
}

/** 검색어를 다듬는다. 직함으로 볼 수 없으면 null. */
export function cleanTitle(text) {
  const title = String(text).normalize("NFC").replace(/\s+/g, " ").trim().toLowerCase();
  if (title.length < 2 || title.length > 40) return null;
  if (!/[가-힣a-z]/.test(title) || /[ㄱ-ㅎㅏ-ㅣ]/.test(title)) return null;
  return title;
}
