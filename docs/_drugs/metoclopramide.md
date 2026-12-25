---
layout: default
title: Metoclopramide
parent: 모델 예측만 (L5)
nav_order: 512
evidence_level: L5
indication_count: 2
monitor_inn: "METOCLOPRAMIDE"
predicted_indications: ["gastroduodenitis", "peptic ulcer perforation"]
last_modified_at: 2026-11-24
description: "Metoclopramide: 예측 신규 적응증 위십이지장염 (gastroduodenitis) (근거 수준 L5). 기존 적응증: (성인) ㆍ 항암화학요법 후 지연된 구역ㆍ구토 예방 ㆍ 방사선요법 유발 구역ㆍ구토 예방 ㆍ 구역ㆍ구토의…"
---

# Metoclopramide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Metoclopramide: 위장관 운동 촉진제(D2 길항·5-HT4 작용) → 위십이지장염 (gastroduodenitis)
{: .text-alpha }

## 한 문장 요약

Metoclopramide는 도파민 D2 수용체 길항과 5-HT4 수용체 작용을 통해 위장관 운동을 촉진하는 약물입니다.
TxGNN 모델은 **위십이지장염(gastroduodenitis)**에 효과가 있을 수 있다고 예측하지만, 이 질환 자체를 직접 연구한 임상시험이나 문헌은 확인되지 않았습니다. 현재 근거는 모델 예측 수준(L5)입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | (성인) ㆍ 항암화학요법 후 지연된 구역ㆍ구토 예방 ㆍ 방사선요법 유발 구역ㆍ구토 예방 ㆍ 구역ㆍ구토의 증상 치료 (1∼18세 소아) ㆍ 2차 치료로써 항암화학요법 후 지연된 구역ㆍ구토 예방 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197200484/EE)) |
| 예측 신규 적응증 | 위십이지장염 (gastroduodenitis) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 8건) |
| 허가증 수 | 8건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Metoclopramide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “메토클로프라미드는 위, 담즙 또는 췌장 분비를 자극하지 않으면서 상부 위장관의 운동성을 자극한다. 위식도 역류 및 급성 및 재발성 당뇨병성 위마비의 치료에서 메토클로프라미드의 정확한 작용 기전은 완전히 확립되지 않았다.” 영어 원문: "Metoclopramide stimulates motility of the upper gastrointestinal tract without stimulating gastric, biliary, or pancreatic secretions. The exact mechanism of action of metoclopramide in the treatment of gastroesophageal reflux and acute and recurrent diabetic gastroparesis has not been fully established." ([DailyMed: Reglan (metoclopramide hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de55c133-eb08-4a35-91a2-5dc093027397), 버전 2026-02-09; 확인일 2026-11-19). 다만 수집된 문헌에 따르면 metoclopramide는 도파민 D2 길항, 5-HT4 작용, 콜린성 전달 강화를 통해 위-십이지장 협응과 위 배출을 개선하는 위장관 운동 촉진제로 알려져 있습니다.

위십이지장염에는 운동 장애와 오심·구토가 동반될 수 있어, 이러한 증상 완화 측면에서 기전상 연관성을 생각해 볼 수 있습니다. 다만 이는 항염증 효과가 아니라 증상 완화 목적의 가설입니다.

수집된 근거는 사람의 위십이지장 운동 연구(PMID 7886398, 8179003)와 상부위장관 출혈 환자의 내시경 시야 확보 RCT(PMID 38059896, 42259699)입니다. 이들은 위십이지장염 치료가 아니라 운동 기능 또는 시술 보조를 다룬 연구이므로, 증상 완화나 질병 조절에 대한 근거는 간접적입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

위십이지장염 자체를 직접 다룬 문헌은 없었으며, 아래는 관련성이 있는 주요 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [38059896](https://pubmed.ncbi.nlm.nih.gov/38059896/) | 2024 | RCT | Am J Gastroenterol | 활동성 상부위장관 출혈 환자에서 내시경 위 시야 확보를 위한 정맥 metoclopramide의 효과 평가 |
| [42259699](https://pubmed.ncbi.nlm.nih.gov/42259699/) | 2026 | RCT | Rev Gastroenterol Mex | 상부위장관 출혈에서 고용량 metoclopramide 대 위약의 위십이지장 시야 확보 비교 |
| [7886398](https://pubmed.ncbi.nlm.nih.gov/7886398/) | 1994 | 생리학 연구 | Scand J Gastroenterol | cisapride와 metoclopramide가 사람의 식후·공복기 antroduodenal 운동에 미치는 영향 |
| [8179003](https://pubmed.ncbi.nlm.nih.gov/8179003/) | 1994 | 기전 연구 | Am J Physiol | 개에서 cisapride, metoclopramide, domperidone의 위십이지장 배출 수축 기전 비교 |
| [7072665](https://pubmed.ncbi.nlm.nih.gov/7072665/) | 1982 | 임상 관찰 | Am J Dis Child | 소아의 위정체·원인 불명 구토에서 metoclopramide가 위십이지장 운동을 증가시킴 |
| [6382574](https://pubmed.ncbi.nlm.nih.gov/6382574/) | 1984 | 리뷰 | Scand J Gastroenterol Suppl | 도파민 길항제가 상부위장관 운동에 미치는 영향 |
| [18321441](https://pubmed.ncbi.nlm.nih.gov/18321441/) | 2008 | Review | Curr Treat Options Gastroenterol | 오심·구토의 원인과 관리 |

<!-- review:begin kr-lt-20261225-metoclopramide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Metoclopramide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01984931](https://clinicaltrials.gov/study/NCT01984931) | Study of Trimebutine Maleate (NEWBUTIN SR 300 mg Tab)for Treatment of Post Operative Nausea and Vomiting | Phase 3 | Unknown | 45 | Chungmu General Hopsital | 2013-10 – 2013-12 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-metoclopramide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197200484 | 맥페란정(메토클로프라미드) | 흰색의 원형 필름코팅정 | 동화약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197200484/EE) | 유효 |

위 표는 허가 8건 중 1건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-metoclopramide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Metoclopramide의 자료에는 허가 8건이 있고, 그중 6건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223013]메토클로프라미드염산염수화물 | 4 |
| 주성분 (MFDS 원문) | [M050465]메토클로프라미드 | 1 |
| 주성분 (MFDS 원문) | [M095620]다이제트100\|[M050855]시메치콘\|[M050466]염산메토클로프라미드 | 1 |
| 업체 | 동화약품(주) | 2 |
| 업체 | (주)제일제약 | 1 |
| 업체 | 한국유니온제약(주) | 1 |
| 업체 | 대한약품공업(주) | 1 |
| 업체 | 제일약품(주) | 1 |
| 제형 구성 | 단일제 | 5 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-metoclopramide-1 -->

## 안전성 고려사항

- **약물 상호작용**: 조회된 상호작용은 총 100건이며, 이 중 주요 등급은 다음과 같습니다.
  - 주요(Major): Tramadol, Amisulpride
  - 중등도(Moderate): Fentanyl, Codeine, Dihydrocodeine, Alprazolam, Amitriptyline, Amantadine, Ethanol, Cetirizine 등 중추신경억제 및 진정 작용과 관련된 약물이 다수 포함됨
  - 경미(Minor): Acetaminophen

허가사항의 경고 및 금기 정보는 데이터에 없으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
위십이지장염을 직접 연구한 임상시험이나 문헌이 없고, 확인된 연구는 운동 기능과 내시경 시야 확보에 관한 간접적 근거뿐입니다. 이 약의 효과는 증상 완화에 국한될 것으로 보이며, 질병 조절 근거는 없습니다.

**진행하려면 필요한 것:**
- 위십이지장염 환자를 대상으로 한 증상 개선 임상 근거
- 허가사항(경고·금기) 확보 및 안전성 검토
- 상세한 작용 기전(MOA) 데이터 보충
- 한국 허가 적응증 텍스트 및 시판 상태 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Reglan (metoclopramide hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de55c133-eb08-4a35-91a2-5dc093027397) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

