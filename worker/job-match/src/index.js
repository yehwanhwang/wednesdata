/* 일자리 전망 검색창(home/job-search)이 사전에서 못 찾은 직함을 클로드에게 물어보는 중계 서버.
   API 키를 공개 페이지에 둘 수 없어서 있다. 키는 Cloudflare의 비밀 값 ANTHROPIC_API_KEY에만 둔다. */
import Anthropic from "@anthropic-ai/sdk";
import { match } from "./match.js";
import { allowedOrigin, cleanTitle } from "./request.js";
export { Ledger } from "./ledger.js";

function reply(origin, status, body) {
  return Response.json(body, {
    status,
    headers: { "Access-Control-Allow-Origin": origin, Vary: "Origin", "Cache-Control": "no-store" },
  });
}

// 프롬프트나 직업 목록을 크게 바꾸면 이 이름을 바꾼다. 저장해 둔 옛 답 대신 새로 묻게 된다
const ANSWERS = "2026-12-22-b";

export default {
  async fetch(request, env) {
    const origin = allowedOrigin(request.headers.get("Origin"));
    if (!origin || request.method !== "POST") return new Response("Not found", { status: 404 });

    if (Number(request.headers.get("Content-Length")) > 500) return reply(origin, 413, { error: "too long" });
    const title = cleanTitle(await request.text());
    if (!title) return reply(origin, 400, { error: "not a title" });

    const visitor = request.headers.get("CF-Connecting-IP") ?? "unknown";
    if (!(await env.PER_VISITOR.limit({ key: visitor })).success) return reply(origin, 429, { error: "slow down" });
    if (!env.ANTHROPIC_API_KEY) return reply(origin, 503, { error: "no key" });

    const ledger = env.LEDGER.getByName(ANSWERS);
    const day = new Date().toISOString().slice(0, 10);
    const entry = await ledger.open(title, day, Number(env.DAILY_LIMIT));
    if (entry.jobs) return reply(origin, 200, { jobs: entry.jobs });
    if (entry.full) return reply(origin, 429, { error: "daily limit" });

    try {
      const jobs = await match(title, env.ANTHROPIC_API_KEY, env.ANTHROPIC_BASE_URL ? { baseURL: env.ANTHROPIC_BASE_URL } : {});
      await ledger.save(title, jobs);
      return reply(origin, 200, { jobs });
    } catch (error) {
      if (error instanceof Anthropic.AuthenticationError) console.error("API 키를 확인하세요", error.status);
      else if (error instanceof Anthropic.RateLimitError) console.error("API 한도에 걸렸습니다", error.status);
      else if (error instanceof Anthropic.APIError) console.error("API 오류", error.status, error.message);
      else console.error("답을 읽지 못했습니다", error.message);
      return reply(origin, 502, { error: "no answer" });
    }
  },
};
