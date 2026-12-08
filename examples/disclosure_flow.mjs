// Weekly counts of share-count-changing filings (buybacks, cancellations,
// rights offerings, CBs, BWs) by market. Node 18+, no dependencies.
// Usage: RAPIDAPI_KEY=... node examples/disclosure_flow.mjs
const HOST = "korea-open-data-api.p.rapidapi.com";
const key = process.env.RAPIDAPI_KEY;
if (!key) {
  console.error("set RAPIDAPI_KEY to your RapidAPI key");
  process.exit(1);
}
const res = await fetch(`https://${HOST}/v1/market/disclosure-flow.json`, {
  headers: { "x-rapidapi-host": HOST, "x-rapidapi-key": key },
});
if (!res.ok) throw new Error(`HTTP ${res.status}`);
const doc = await res.json();
for (const w of doc.weeks.slice(-8)) {
  const y = w.markets.Y ?? {}, k = w.markets.K ?? {};
  console.log(
    `${w.week} (${w.start}..${w.end})  KOSPI shrink ${y.shrink} grow ${y.grow}  KOSDAQ shrink ${k.shrink} grow ${k.grow}`,
  );
}
console.log("last 4 weeks vs prior 52:", JSON.stringify(doc.recent));
