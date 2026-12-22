import { DurableObject } from "cloudflare:workers";

/** 한 번 물은 직함의 답을 저장하고, 하루에 클로드를 부른 횟수를 센다. */
export class Ledger extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    ctx.storage.sql.exec("CREATE TABLE IF NOT EXISTS answers (title TEXT PRIMARY KEY, jobs TEXT NOT NULL)");
    ctx.storage.sql.exec("CREATE TABLE IF NOT EXISTS calls (day TEXT PRIMARY KEY, n INTEGER NOT NULL)");
  }

  /** 저장한 답이 있으면 그 답을, 없으면 오늘 한 번 더 불러도 되는지를 돌려준다. */
  open(title, day, limit) {
    const saved = this.ctx.storage.sql.exec("SELECT jobs FROM answers WHERE title = ?", title).toArray()[0];
    if (saved) return { jobs: JSON.parse(saved.jobs) };
    const used = this.ctx.storage.sql.exec("SELECT n FROM calls WHERE day = ?", day).toArray()[0]?.n ?? 0;
    if (used >= limit) return { full: true };
    this.ctx.storage.sql.exec("INSERT INTO calls (day, n) VALUES (?, 1) ON CONFLICT (day) DO UPDATE SET n = n + 1", day);
    return {};
  }

  save(title, jobs) {
    this.ctx.storage.sql.exec("INSERT OR REPLACE INTO answers (title, jobs) VALUES (?, ?)", title, JSON.stringify(jobs));
  }
}
