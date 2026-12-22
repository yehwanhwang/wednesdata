import test from "node:test";
import assert from "node:assert/strict";
import { allowedOrigin, cleanTitle } from "../src/request.js";

test("직함을 다듬는다", () => {
  assert.equal(cleanTitle("  세일즈포스   관리자 "), "세일즈포스 관리자");
  assert.equal(cleanTitle("Solution Architect"), "solution architect");
});

test("직함으로 볼 수 없는 말은 묻지 않는다", () => {
  for (const text of ["", "가", "개발ㅈ", "12345", "가".repeat(41)]) assert.equal(cleanTitle(text), null, text);
});

test("웬즈데이터 주소만 받는다", () => {
  assert.equal(allowedOrigin("https://www.wednesdata.com"), "https://www.wednesdata.com");
  assert.equal(allowedOrigin("https://www.wednesdata.com.example.com"), null);
  assert.equal(allowedOrigin(null), null);
});
