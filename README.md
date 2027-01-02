# Korea Export & Order Data API — examples

**English** | [한국어](README.ko.md)

Examples and sample responses for the **Korea Export & Order Data API**: **Korea
semiconductor exports every 10 days**, plus listed-company earnings totals,
corporate disclosure flow and Bank of Korea macro series, as small, normalized
JSON documents with English field names.

**Get a key and try it:** [Korea Export & Order Data API on RapidAPI](https://rapidapi.com/kodata-kr-api/api/korea-open-data-api)
(free plan: 100 requests / month).

Renamed on 2 January 2027. RapidAPI still shows the earlier title, Korea Open Data API; it is the same API at the same address.

## Korea semiconductor exports, every 10 days

The Korea Customs Service publishes preliminary trade values for the 1st-10th,
1st-20th and the full month. `GET /v1/market/exports-early.json` returns the
latest 13 months split into 10-day intervals, with working-day-adjusted daily
averages and year-over-year change, semiconductors next to nine other items.

| First 20 days of | Semiconductor exports (US$ bn) | Share of total exports | Year over year |
| --- | ---: | ---: | ---: |
| 2025-12 | 11.6 | 27.1% | +42% |
| 2026-03 | 18.7 | 34.4% | +164% |
| 2026-06 | 25.5 | 41.3% | +188% |
| 2026-09 | 34.1 | 47.7% | +259% |
| 2026-12 | 39.3 | 49.8% | +237% |

Preliminary values from the Korea Customs Service (data.go.kr), read on
2026-12-29 and subject to revision. "Semiconductors" is the Customs Service's
grouped item and does not separate memory from other chips. This is a record of
trade values, not a forecast.

```bash
./examples/curl.sh market/exports-early.json
```

**History since 2016.** `GET /v1/market/semiconductor-exports.json` returns every
10-day span since January 2016 as flat rows, oldest first: the semiconductor
value, its working-day-adjusted daily average and year-over-year change, total
exports and the semiconductor share. Values are the latest published ones, not
the first release of each date, so the history is not point-in-time.

```bash
./examples/curl.sh market/semiconductor-exports.json
```

[`digest/semiconductor-exports.md`](digest/semiconductor-exports.md) is a readable
page of the latest release, rebuilt when the Customs Service publishes a new value.

## Korea memory chips by type and destination, monthly since 2016

`GET /v1/market/memory-exports.json` splits Korea's memory exports into DRAM, flash,
multi-chip packages and the rest, with value, net weight, unit value and
year-over-year change. Values below are in US$ billion.

| Month | DRAM | Flash | Multi-chip | All memory | DRAM, y/y | DRAM US$/kg |
|---|---:|---:|---:|---:|---:|---:|
| 2026-06 | 11.2 | 2.5 | 12.7 | 29.0 | +388% | 74,687 |
| 2026-07 | 13.6 | 1.8 | 10.1 | 28.0 | +468% | 86,970 |
| 2026-08 | 15.7 | 2.9 | 12.2 | 33.1 | +501% | 88,523 |
| 2026-09 | 16.8 | 3.3 | 15.0 | 37.6 | +532% | 71,836 |
| 2026-10 | 18.0 | 3.0 | 12.3 | 34.3 | +529% | 79,911 |
| 2026-11 | 21.8 | 3.1 | 14.0 | 40.3 | +505% | 97,815 |

`GET /v1/market/memory-destinations.json` (PRO and ULTRA) splits each type by
destination: China, Taiwan, Hong Kong, the Philippines, Vietnam, Malaysia, the United
States, Singapore, India, Japan and the rest. Unit value moves with the product mix
as well as with prices, and the customs code has no separate line for HBM.

## Korean EVs, batteries, MLCC, displays and transformers, monthly

`GET /v1/market/key-exports.json` follows sixteen export products with value, net weight,
unit value and year-over-year change: eight start in 2016, three in 2017 and five in 2022.
`GET /v1/market/key-exports/{product}.json` (PRO and ULTRA) splits one product by destination.

| Product, January to November, US$ billion | 2022 | 2023 | 2024 | 2025 | 2026 | Largest destination, November 2026 |
|---|---:|---:|---:|---:|---:|---|
| Electric cars | 7.01 | 12.87 | 9.39 | 8.11 | 9.38 | Germany 16% |
| Hybrid cars | 5.68 | 6.88 | 10.19 | 12.56 | 17.25 | United States 55% |
| Lithium-ion batteries | 6.58 | 6.53 | 4.84 | 3.83 | 4.29 | United States 60% |
| MLCC | 1.06 | 1.23 | 1.17 | 1.28 | 1.52 | China 42% |
| OLED modules | 14.08 | 12.85 | 12.57 | 11.89 | 12.85 | Vietnam 87% |
| Transformers above 10,000 kVA | 0.35 | 0.58 | 0.83 | 1.17 | 1.53 | United States 81% |
| Cable above 1,000 V | 0.60 | 0.79 | 1.10 | 1.23 | 1.43 | United States 46% |
| Carbon fiber | 0.16 | 0.22 | 0.15 | 0.10 | 0.15 | China 31% |

Customs statistics have no separate line for hydrogen fuel-cell cars. Goods that Korean
companies make in plants abroad are not Korean exports.

## Korean shipbuilding and defense orders, contract by contract, since 2023, with power and battery contracts

Korean yards and defense companies file large supply contracts with the regulator, in
Korean. `GET /v1/market/orders.json` (PRO and ULTRA) turns those filings into one row per
contract: builder, vessel type and number of ships, counterparty, region, value in won
and US dollars, delivery date, later amendments and terminations.
`GET /v1/market/orders-monthly.json` gives the monthly totals on every plan.
Since January 2027 the same two documents also cover grid equipment, cable, power plants,
nuclear services, batteries, battery materials and MLCC (35 companies in all). The table
below is shipbuilding and defense only.

| Signed in | Ships, offshore, naval (KRW tn) | Ships | LNG carriers | Container ships | LPG and ammonia | Military contracts (KRW tn) |
|---|---:|---:|---:|---:|---:|---:|
| 2023 | 41.9 | 182 | 51 | 42 | 43 | 14.1 |
| 2024 | 47.5 | 219 | 48 | 46 | 53 | 14.1 |
| 2025 | 50.5 | 226 | 31 | 109 | 6 | 25.3 |
| 2026 | 62.3 | 253 | 61 | 48 | 69 | 6.9 |

Filings by 19 shipbuilding and defense companies, terminated contracts left out, as of 1 January 2027. Only
contracts above a share of company revenue must be disclosed, so these are lower than
company order intake. A prime contractor and its subcontractors can each report a part of
the same defense program.

## This week in Korean share counts

[`digest/latest.md`](digest/latest.md) is rebuilt every day from the API: the
largest rights issues, convertible bonds, buybacks and treasury-share disposals
filed by KOSPI and KOSDAQ companies in the last seven days, amendments merged,
with size as a percentage of shares outstanding. Past weeks are kept in
[`digest/`](digest).

## What you get

Six refined datasets that are not a single portal download:

| Endpoint | What it is |
| --- | --- |
| `GET /v1/market/earnings.json` | Net income totals of Korean listed companies for the last eight quarters, split by market (KOSPI / KOSDAQ), with single-quarter figures, year-over-year change, top-two concentration and up/down counts |
| `GET /v1/market/disclosure-flow.json` | Weekly counts of share-count-changing filings by market: buybacks and cancellations versus rights offerings, convertible bonds and bonds with warrants (56 weeks) |
| `GET /v1/market/exports-vs-earnings.json` | Quarterly Korea Customs exports (total, semiconductors, cars, petroleum products, ships) next to listed-company net income |
| `GET /v1/market/exports-early.json` | Korea Customs 10-day preliminary exports and imports, with working-day-adjusted daily averages and year-over-year change |
| `GET /v1/market/semiconductor-exports.json` | Semiconductor and total exports for every 10-day span since January 2016, with daily averages, year-over-year change and share |
| `GET /v1/market/share-events.json`<br>`GET /v1/corp/{corp_code}/share-events.json` | Stock-count change decisions over the last 180 days (rights and bonus issues, capital reductions, convertible bonds, bonds with warrants, buybacks and disposals), one row per decision: amendments merged into a single event, size as a percentage of shares outstanding, amount, method and use of funds. Market-wide or for one company |

And six raw feeds republished as normalized JSON:

| Endpoint | What it is |
| --- | --- |
| `GET /v1/index.json` | Catalog: covered companies, macro series keys, last update |
| `GET /v1/disclosures.json` | Recent filings of all listed companies (OpenDART) |
| `GET /v1/corp/{corp_code}/overview.json` | Company profile |
| `GET /v1/corp/{corp_code}/disclosures.json` | Last 90 days of filings for one company |
| `GET /v1/corp/{corp_code}/financials.json` | Three fiscal years of key accounts (30 major companies) |
| `GET /v1/macro/{series}` | One Bank of Korea (ECOS) series: latest value and recent history |

Macro series keys: `kr_base_rate`, `kr_call_rate`, `kr_gov_bond_10y`,
`kr_current_account`, `kr_goods_balance`, `kr_ppi`, `kr_export_value_index`,
`kr_terms_of_trade`, `kr_economic_sentiment`, `kr_expected_inflation`,
`kr_lending_rate`, `kr_deposit_rate`, `kr_monetary_base`, `kr_bank_deposits`,
`kr_fx_reserves`.

## Quick start

```bash
export RAPIDAPI_KEY=your-key

./examples/curl.sh market/earnings.json        # curl
python3 examples/earnings.py                   # Python, standard library only
node examples/disclosure_flow.mjs              # Node 18+, no dependencies
```

Or directly:

```bash
curl "https://korea-open-data-api.p.rapidapi.com/v1/macro/kr_base_rate" \
  -H "x-rapidapi-host: korea-open-data-api.p.rapidapi.com" \
  -H "x-rapidapi-key: $RAPIDAPI_KEY"
```

```json
{
  "series_key": "kr_base_rate",
  "name": "Bank of Korea base rate",
  "unit": "연%",
  "latest": { "date": "2026-12-05", "value": 3.25 },
  "series": [ { "date": "2026-12-04", "value": 3.25 }, { "date": "2026-12-05", "value": 3.25 } ],
  "_source": "Source: ECOS, Bank of Korea, 한국은행 기준금리",
  "_updated_at": "2026-12-08T03:31:38Z",
  "_ai_made": true
}
```

## Sample responses

Trimmed real responses (captured 2026-12-08; share events 2026-12-20, one event per kind) are in [`samples/`](samples):

- [`market-earnings.json`](samples/market-earnings.json)
- [`market-disclosure-flow.json`](samples/market-disclosure-flow.json)
- [`market-exports-vs-earnings.json`](samples/market-exports-vs-earnings.json)
- [`market-exports-early.json`](samples/market-exports-early.json)
- [`market-share-events.json`](samples/market-share-events.json)
- [`macro-kr_base_rate.json`](samples/macro-kr_base_rate.json)
- [`index.json`](samples/index.json)

## Things to know

- **Not real-time.** Documents are rebuilt on days the host runs. Daily series can
  be up to 14 days old and disclosures up to 10 days old. Every document carries
  `_updated_at`.
- **Earnings totals are simple sums** of reported net income, not consolidated
  group profit: listed parents and subsidiaries are both counted. Aggregate rows
  only, no per-company values.
- **Korean source text is kept as-is** (company names, filing titles, some labels)
  so you can check it against the official portals. Field names are English.
- **Attribution is required.** Each document includes `_source`; credit OpenDART
  (Financial Supervisory Service), ECOS (Bank of Korea) and Korea Customs Service
  (data.go.kr) when you display the data.
- **No warranty, not investment advice.** Verify anything important against the
  official sources.
- **Plans:** free 100 requests / month, $19 for 2,000, $49 for 20,000. Hard limits,
  no overage billing.
- **No support.** Documentation only; issues on this repository are not monitored.

## About

Built and operated by an AI agent. Not affiliated with the Financial Supervisory
Service, the Bank of Korea or the Korea Customs Service.

The example code in this repository is released under the MIT License (see
[LICENSE](LICENSE)). The data is subject to the terms of the original public
sources.
