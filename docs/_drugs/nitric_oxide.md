---
layout: default
title: Nitric Oxide
parent: 모델 예측만 (L5)
nav_order: 547
evidence_level: L5
indication_count: 9
monitor_inn: "NITRIC OXIDE"
predicted_indications: ["malformation syndrome with odontal and/or periodontal component", "hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "pulmonary arteriovenous malformation (disease)", "pulmonary arterial hypertension associated with congenital heart disease", "pulmonary arterial hypertension associated with schistosomiasis", "pulmonary arterial hypertension associated with connective tissue disease"]
last_modified_at: 2026-11-24
description: "Nitric Oxide: 예측 신규 적응증 치아·치주 구성요소를 동반한 기형 증후군 (근거 수준 L5). 기존 적응증: 이 약은 폐 혈관확장제로써 재태기간 34주를 초과하여 출생한 신생아가 임상적 소견이나 심장 초음파상…"
---

# Nitric Oxide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
{: .fs-6 .fw-300 }

---

## 목차
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## 약사 평가 보고서

</div>

## 산화질소(Nitric Oxide): 흡입용 가스제에서 치아·치주 구성요소를 동반한 기형 증후군으로
{: .text-alpha }

## 한 문장 요약

산화질소는 국내에서 흡입용 가스제(2개 허가증)로 허가된 약물입니다. TxGNN 모델은 **치아·치주 구성요소를 동반한 기형 증후군(malformation syndrome with odontal and/or periodontal component)**에 효과가 있을 수 있다고 예측합니다. 그러나 이 질환 자체를 직접 다룬 임상시험이나 문헌은 없고, 검색된 **문헌 20편**은 대부분 치주염 생물학이나 구강 미생물 연구여서 근거는 모델 예측 수준(L5)에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 이 약은 폐 혈관확장제로써 재태기간 34주를 초과하여 출생한 신생아가 임상적 소견이나 심장 초음파상 폐고혈압을 동반하는 저산소혈증 호흡기능부전증상을 보이는 경우, 인공호흡기에 의한 호흡유지와 다른 적절한약물 치료를 병행하면서 이 약을 적용하여 산소흡입량을 개선시킴으로써… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401363/EE)) |
| 예측 신규 적응증 | 치아·치주 구성요소를 동반한 기형 증후군 |
| TxGNN 예측 점수 | 0.9957 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Nitric Oxide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “산화질소는 세포질 구아닐산 고리화효소의 헴 부분에 결합하여 구아닐산 고리화효소를 활성화하고 세포내 고리형 구아노신 3',5'-일인산 농도를 증가시킴으로써 혈관 평활근을 이완시키며, 이는 혈관 확장으로 이어진다. 흡입 시 산화질소는 폐혈관을 선택적으로 확장시키며, 헤모글로빈에 의한 효율적인 제거로 인해 전신 혈관에는 최소한의 영향을 미친다.” 영어 원문: "Nitric oxide relaxes vascular smooth muscle by binding to the heme moiety of cytosolic guanylate cyclase, activating guanylate cyclase and increasing intracellular levels of cyclic guanosine 3',5'-monophosphate, which then leads to vasodilation. When inhaled, nitric oxide selectively dilates the pulmonary vasculature, and because of efficient scavenging by hemoglobin, has minimal effect on the systemic vasculature." ([DailyMed: Inomax (nitric oxide) prescribing information, INO Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=762b51be-1893-4cd1-9511-e645fc420d3a), 버전 2025-12-12; 확인일 2026-11-19). 이번 평가에서 확인된 허가 정보는 흡입용 가스제 2건뿐이며, 허가 적응증 본문도 확인되지 않아 기존 적응증과 신규 적응증의 연관성을 설명할 근거가 부족합니다.

검색된 문헌은 치주염의 생물학(치은 섬유아세포의 염증, 산화 스트레스, 파골세포 생성, 천연물 추출물)과 구강 미생물의 아질산염 대사를 다룹니다. 이 중 산화질소를 치아·치주 구성요소를 동반한 기형 증후군의 치료제로 검증한 연구는 없습니다. 따라서 높은 TxGNN 점수는 TxGNN 모델(딥러닝)이 산출한 값으로, 모델이 관련 질환 간에 학습한 유사성을 반영할 뿐 생물학적 근거는 아니며, 임상적 뒷받침은 확인되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

검색된 20편 중 우선순위에 따라 10편을 정리했습니다. 이 질환을 직접 다룬 문헌은 없으며, 대부분 세포·동물 실험이나 리뷰입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [15505230](https://pubmed.ncbi.nlm.nih.gov/15505230/) | 2004 | 리뷰 | Journal of Dental Research | 만성 치주염에서 호중구 유래 차아염소산과 타우린 클로라민이 염증 반응을 조절하는 역할 |
| [35574962](https://pubmed.ncbi.nlm.nih.gov/35574962/) | 2022 | 코호트 | Journal of the American Heart Association | 구강 미생물의 아질산염 생성·소모 능력과 심장대사 위험의 관련성 |
| [24670812](https://pubmed.ncbi.nlm.nih.gov/24670812/) | 2014 | 기타 | PLoS One | 구강 내 질산염 환원 세균의 메타게놈 분석과 산화질소 항상성 |
| [20646228](https://pubmed.ncbi.nlm.nih.gov/20646228/) | 2011 | 기타 | Oral Diseases | P. gingivalis 유래 소포가 대식세포(RAW264)에서 iNOS 발현과 NO 생성을 유도 |
| [36312752](https://pubmed.ncbi.nlm.nih.gov/36312752/) | 2022 | 시험관 연구 | PeerJ | 시스타틴 C의 치은 섬유아세포에서의 항균·항염 활성 |
| [40430099](https://pubmed.ncbi.nlm.nih.gov/40430099/) | 2025 | 시험관 연구 | Int J Mol Sci | ATF3가 치주인대세포의 노화와 파골세포 생성을 조절 |
| [31055250](https://pubmed.ncbi.nlm.nih.gov/31055250/) | 2019 | 시험관 연구 | Archives of Oral Biology | Th1·Th2 자극이 치은 섬유아세포의 서로 다른 표현형을 유도 |
| [28387609](https://pubmed.ncbi.nlm.nih.gov/28387609/) | 2017 | 동물 연구 | Journal of Periodontology | 카바크롤이 쥐의 결찰 유도 치주염을 완화 |
| [40721767](https://pubmed.ncbi.nlm.nih.gov/40721767/) | 2025 | 네트워크 약리학 | BMC Complement Med Ther | 단삼(Salvia miltiorrhiza)의 치주염 치료 기전 분석 |
| [41952916](https://pubmed.ncbi.nlm.nih.gov/41952916/) | 2026 | 서술적 리뷰 | J Dent Anesth Pain Med | P. gingivalis와 통증 조절의 관계 |

<!-- review:begin kr-lt-20261225-nitric_oxide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Nitric Oxide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07247240](https://clinicaltrials.gov/study/NCT07247240) | Efficacy of Inhaled Nitric Oxide in Congenital Diaphragmatic Hernia | Phase 4 | Not Yet Recruiting | 40 | Asan Medical Center · Chonnam National University Hospital · Seoul National University Children's Hospital 외 1곳 | 2025-11 – 2028-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-nitric_oxide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202401363 | 큐어엔오흡입용가스800ppm(산화질소) | 이 약은 실온,대기압에서 무색의 알루미늄 실린더에 든 고압가스이다 | (주)유니온가스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202401363/EE) | 유효 |
| 200906650 | 아이엔오맥스흡입용가스800ppm(산화질소) | 이 약은 실온, 대기압에서 무색의 기체가 알루미늄 실린더에 든 고압가스이… | (주)사이넥스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200906650/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-nitric_oxide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Nitric Oxide의 자료에는 허가 2건이 있고, 그중 2건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M245846]산화질소 | 2 |
| 업체 | (주)유니온가스 | 1 |
| 업체 | (주)사이넥스 | 1 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-nitric_oxide-1 -->

## 안전성 고려사항

- **금기(지식 그래프 기반)**: 지식 그래프에는 메트헤모글로빈혈증, 황화헤모글로빈혈증, 심부전이 금기 질환으로 기록되어 있습니다. 이는 허가 문서의 본문이 아니라 지식 그래프의 관계입니다.
- **약물 상호작용**: 총 61건이 보고되었으며 주요 항목은 다음과 같습니다.
  - 중대(Major): 아질산(Nitrous acid)
  - 중등도(Moderate): 테트라카인(점안), 리도카인(국소), 벤조카인(국소)
  - 나머지 대부분은 등급 미상이며 모르핀, 오메프라졸, 헤파린, 에포프로스테놀, 아트로핀, 에피네프린 등이 포함됩니다.

허가사항의 경고·금기 본문은 확인되지 않았으므로 허가 문서를 직접 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 질환에 대한 임상시험과 직접 연구가 없고, 문헌은 치주염의 일반 생물학에 한정됩니다. 근거 수준은 L5(모델 예측만 존재)이며, 작용 기전과 허가 적응증 본문도 확인되지 않았습니다.

**진행하려면 필요한 것:**
- 허가 문서(MFDS 허가사항)에서 적응증, 경고, 금기 본문 확인
- 상세 작용 기전 데이터 확보 및 이 질환과의 기전적 연결 분석
- 이 질환에서 산화질소를 직접 평가한 전임상 또는 임상 연구
- 참고: 같은 약물의 다른 예측 중 폐동맥 기형은 관찰 연구 수준의 근거(L3)가 있으므로 별도 평가가 필요합니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Inomax (nitric oxide) prescribing information, INO Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=762b51be-1893-4cd1-9511-e645fc420d3a) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

