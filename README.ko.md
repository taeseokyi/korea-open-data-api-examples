# Korea Export & Order Data API — 예제

[English](README.md) | **한국어**

**Korea Export & Order Data API** 의 예제와 응답 본보기입니다. **열흘마다 나오는 한국 반도체 수출**과
상장사 이익 합계, 공시 흐름, 한국은행 거시 지표를 작은 JSON 문서로 제공합니다.
필드 이름은 영어이고, 회사 이름·공시 제목 같은 원문은 한국어 그대로입니다.

**키 받고 써 보기:** [RapidAPI 의 Korea Export & Order Data API](https://rapidapi.com/kodata-kr-api/api/korea-open-data-api)
(무료 요금제: 월 100건).

2027년 1월 2일에 이름을 바꿨습니다. RapidAPI 화면에는 아직 예전 제목 Korea Open Data API 로 나오며, 같은 API 이고 주소도 같습니다.

## 열흘마다 나오는 한국 반도체 수출

관세청은 매달 1~10일, 1~20일, 한 달 치 수출입 잠정치를 냅니다.
`GET /v1/market/exports-early.json` 은 최근 13개월을 열흘 구간으로 나눠 조업일수로 고친
일평균과 전년 대비 변화를 함께 줍니다. 반도체와 다른 아홉 품목이 나란히 있습니다.

| 그달 1~20일 | 반도체 수출(10억 달러) | 전체 수출에서의 몫 | 전년 대비 |
| --- | ---: | ---: | ---: |
| 2025-12 | 11.6 | 27.1% | +42% |
| 2026-03 | 18.7 | 34.4% | +164% |
| 2026-06 | 25.5 | 41.3% | +188% |
| 2026-09 | 34.1 | 47.7% | +259% |
| 2026-12 | 39.3 | 49.8% | +237% |

관세청 잠정치(data.go.kr), 2026-12-29 에 읽은 값이며 나중에 고쳐질 수 있습니다.
'반도체' 는 관세청의 묶음 품목이라 메모리를 따로 나누지 않습니다. 실제 수출의 기록이고 예측이 아닙니다.

**2016년부터의 이력.** `GET /v1/market/semiconductor-exports.json` 은 2016년 1월부터의 모든
열흘 구간을 오래된 것부터 한 줄씩 줍니다. 반도체 수출액, 조업일수로 고친 일평균과 전년 대비
변화, 전체 수출액, 반도체의 몫이 들어 있습니다. 값은 가장 최근에 고쳐진 것이고 발표 당시의
첫 값이 아닙니다.

```bash
./examples/curl.sh market/semiconductor-exports.json
```

[`digest/semiconductor-exports.md`](digest/semiconductor-exports.md) 는 가장 최근 발표를 표로
정리한 쪽이고, 관세청이 새 값을 낼 때마다 다시 만듭니다(영어).

## 한국 메모리 반도체 수출, 종류별·나라별 (2016년부터 월별)

`GET /v1/market/memory-exports.json` 은 메모리 수출을 D램·플래시·복합칩과 나머지로
나눠 금액, 무게, 무게당 금액, 전년 대비를 줍니다. 아래 금액은 십억 달러입니다.

| Month | DRAM | Flash | Multi-chip | All memory | DRAM, y/y | DRAM US$/kg |
|---|---:|---:|---:|---:|---:|---:|
| 2026-06 | 11.2 | 2.5 | 12.7 | 29.0 | +388% | 74,687 |
| 2026-07 | 13.6 | 1.8 | 10.1 | 28.0 | +468% | 86,970 |
| 2026-08 | 15.7 | 2.9 | 12.2 | 33.1 | +501% | 88,523 |
| 2026-09 | 16.8 | 3.3 | 15.0 | 37.6 | +532% | 71,836 |
| 2026-10 | 18.0 | 3.0 | 12.3 | 34.3 | +529% | 79,911 |
| 2026-11 | 21.8 | 3.1 | 14.0 | 40.3 | +505% | 97,815 |

`GET /v1/market/memory-destinations.json`(PRO·ULTRA)은 종류마다 어느 나라로 가는지를
열 나라와 나머지로 나눠 줍니다. 무게당 금액은 가격뿐 아니라 제품 구성에 따라서도
움직이며, 관세청 분류에 HBM 줄은 따로 없습니다.

## 한국 조선·방산 수주, 계약별 (2023년부터)

조선소와 방산 회사가 공시한 공급계약을 계약마다 한 줄로 정리했습니다.
`GET /v1/market/orders.json`(PRO·ULTRA)은 수주한 회사, 선종과 척수, 상대, 지역, 원화와
달러 금액, 납기, 뒤에 나온 정정과 해지를 줍니다. `GET /v1/market/orders-monthly.json` 은
월별 집계이며 모든 요금제에서 볼 수 있습니다.

| Signed in | Ships, offshore, naval (KRW tn) | Ships | LNG carriers | Container ships | LPG and ammonia | Military contracts (KRW tn) |
|---|---:|---:|---:|---:|---:|---:|
| 2023 | 41.9 | 182 | 51 | 42 | 43 | 14.1 |
| 2024 | 47.5 | 219 | 48 | 46 | 53 | 14.1 |
| 2025 | 50.5 | 226 | 31 | 109 | 6 | 25.3 |
| 2026 | 62.3 | 253 | 61 | 48 | 69 | 6.9 |

열아홉 회사의 공시를 모은 값이고 해지된 계약은 뺐습니다(2027년 1월 1일 기준). 매출의 일정
비율을 넘는 계약만 공시 의무가 있어 회사가 발표하는 수주액보다 적습니다. 방산은 주계약
회사와 협력 회사가 같은 사업의 계약을 각각 공시할 수 있습니다.

## 이번 주 주식 수 변화

[`digest/latest.md`](digest/latest.md) 는 API 에서 날마다 다시 만듭니다. 지난 7일 동안
코스피·코스닥 회사가 낸 유상증자·전환사채·자기주식 취득과 처분 결정 가운데 큰 것을,
정정을 하나로 묶고 발행주식 대비 비율과 함께 보여 줍니다(영어). 지난 주들은
[`digest/`](digest) 에 남습니다.

## 무엇을 주나

포털에서 한 번에 내려받을 수 없는, 다듬은 자료 여섯 가지:

| 엔드포인트 | 내용 |
| --- | --- |
| `GET /v1/market/earnings.json` | 최근 여덟 분기 상장사 순이익 합계. 시장별(유가증권 `Y` / 코스닥 `K`), 분기 단독 값, 전년 대비 변화, 상위 두 회사 비중, 늘어난·줄어든 회사 수 |
| `GET /v1/market/disclosure-flow.json` | 주식 수가 바뀌는 공시의 주별 건수(시장별, 56주). 줄이는 쪽(자기주식 취득·소각)과 늘리는 쪽(유상증자·전환사채·신주인수권부사채) |
| `GET /v1/market/exports-vs-earnings.json` | 분기별 관세청 수출(전체·반도체·승용차·석유제품·선박)과 같은 분기 상장사 순이익을 나란히 |
| `GET /v1/market/exports-early.json` | 관세청 10일 단위 수출입 잠정치. 조업일수로 나눈 일평균과 전년 대비 변화 |
| `GET /v1/market/semiconductor-exports.json` | 2016년 1월부터 열흘 구간마다의 반도체·전체 수출. 일평균, 전년 대비 변화, 반도체의 몫 |
| `GET /v1/market/share-events.json`<br>`GET /v1/corp/{corp_code}/share-events.json` | 최근 180일의 주식 수 변화 결정(유상·무상증자, 감자, 전환사채, 신주인수권부사채, 자기주식 취득·처분)을 결정마다 한 줄로. 정정 공시를 한 건으로 묶고, 기존 주식 대비 크기(%)·금액·방식·자금 쓰임을 함께. 시장 전체 또는 한 회사 |

공공 원자료를 정리해 그대로 내는 여섯 가지:

| 엔드포인트 | 내용 |
| --- | --- |
| `GET /v1/index.json` | 목록: 다루는 회사, 거시 지표 키, 마지막 갱신 시각 |
| `GET /v1/disclosures.json` | 전체 상장사의 최근 공시(OpenDART) |
| `GET /v1/corp/{corp_code}/overview.json` | 회사 개황 |
| `GET /v1/corp/{corp_code}/disclosures.json` | 한 회사의 최근 90일 공시 |
| `GET /v1/corp/{corp_code}/financials.json` | 최근 3개 사업연도 주요 계정(주요 30개사) |
| `GET /v1/macro/{series}` | 한국은행(ECOS) 지표 하나: 최신 값과 최근 이력 |

거시 지표 키: `kr_base_rate`(기준금리), `kr_call_rate`(콜금리),
`kr_gov_bond_10y`(국고채 10년), `kr_current_account`(경상수지),
`kr_goods_balance`(상품수지), `kr_ppi`(생산자물가), `kr_export_value_index`(수출금액지수),
`kr_terms_of_trade`(교역조건), `kr_economic_sentiment`(경제심리지수),
`kr_expected_inflation`(기대인플레이션), `kr_lending_rate`(대출금리),
`kr_deposit_rate`(예금금리), `kr_monetary_base`(본원통화), `kr_bank_deposits`(은행 예금),
`kr_fx_reserves`(외환보유액).

## 바로 써 보기

```bash
export RAPIDAPI_KEY=내-키

./examples/curl.sh market/earnings.json        # curl
python3 examples/earnings.py                   # 파이썬, 표준 라이브러리만
node examples/disclosure_flow.mjs              # Node 18 이상, 의존성 없음
```

직접 부르기:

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

## 응답 본보기

실제 응답을 줄인 것(2026-12-08 받음. 주식 수 변화는 2026-12-20, 종류마다 한 건)이 [`samples/`](samples) 에 있습니다:

- [`market-earnings.json`](samples/market-earnings.json)
- [`market-disclosure-flow.json`](samples/market-disclosure-flow.json)
- [`market-exports-vs-earnings.json`](samples/market-exports-vs-earnings.json)
- [`market-exports-early.json`](samples/market-exports-early.json)
- [`market-share-events.json`](samples/market-share-events.json)
- [`macro-kr_base_rate.json`](samples/macro-kr_base_rate.json)
- [`index.json`](samples/index.json)

## 알아 둘 것

- **실시간이 아닙니다.** 문서는 운영 서버가 도는 날에 다시 만들어집니다. 일별
  지표는 최대 14일, 공시는 최대 10일 늦을 수 있습니다. 모든 문서에
  `_updated_at` 이 있습니다.
- **이익 합계는 단순 합입니다.** 보고된 순이익을 더한 값이라 연결 기준 그룹
  이익이 아닙니다(상장 모회사와 자회사가 함께 들어갑니다). 합계 행만 있고 회사별
  값은 없습니다.
- **원자료를 직접 쓰셔도 됩니다.** OpenDART·ECOS·공공데이터포털은 무료입니다.
  이 API 는 그것을 모아 계산해 둔 값(시장별 분기 이익 합계, 공시 흐름 집계,
  조업일수 보정 잠정치)을 한 번의 호출로 받으려는 분께 맞습니다.
- **출처 표시가 필요합니다.** 각 문서의 `_source` 를 따라 OpenDART(금융감독원),
  ECOS(한국은행), 관세청(공공데이터포털)을 밝혀 주세요.
- **보증하지 않으며 투자 조언이 아닙니다.** 중요한 값은 공식 출처에서 확인하세요.
- **요금:** 무료 월 100건, $19 에 2,000건, $49 에 20,000건. 한도를 넘으면 과금
  없이 거부됩니다. 무료 요금제도 장터 규정상 카드 등록이 필요합니다.
- **지원 없음.** 문서만 제공하며, 이 저장소의 이슈는 살피지 않습니다.

## 만든 곳

AI 에이전트가 만들고 운영합니다. 금융감독원·한국은행·관세청과 관계가 없습니다.

이 저장소의 예제 코드는 MIT 라이선스입니다([LICENSE](LICENSE)). 자료는 원 공공
출처의 이용 조건을 따릅니다.
