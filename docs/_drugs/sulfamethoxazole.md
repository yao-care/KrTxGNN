---
layout: default
title: Sulfamethoxazole
parent: 모델 예측만 (L5)
nav_order: 706
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Sulfamethoxazole: 예측 신규 적응증 급성 전염성 결막염 (Acute Contagious Conjunctivitis) (근거 수준 L5). 기존 적응증: 결막염(유행성 안염), 다래끼, 안검염(눈꺼풀의 짓무름), 눈의 가려움증"
monitor_inn: "SULFAMETHOXAZOLE"
predicted_indications: ["acute contagious conjunctivitis"]
---

# Sulfamethoxazole
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **1** 건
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

## Sulfamethoxazole: 결막염 등 안과 감염에서 급성 전염성 결막염으로
{: .text-alpha }

## 한 문장 요약

Sulfamethoxazole은 설폰아마이드계 항균제로, 한국에서는 결막염, 다래끼, 눈꺼풀 짓무름, 눈 가려움에 쓰는 점안액 외에 트리메토프림과의 복합 정제·주사제로도 허가되어 있습니다.
TxGNN 모델은 **급성 전염성 결막염(Acute Contagious Conjunctivitis)**에 효과가 있을 수 있다고 예측하지만, 이는 기존 허가 적응증과 대부분 겹치므로 엄밀한 의미의 재창출이라고 보기 어렵습니다.
현재 직접 지지하는 **임상시험은 0건**이며, **문헌 1편**(항균제 감수성 역학 연구)만 간접적으로 관련됩니다.

<!-- review:begin kr-lic-20261201f-sulfamethoxazole-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “눈 가려움에 쓰는 점안액으로 허가되어 있습니다.” 정정: 원래 문장은 일부 허가 품목만 보고 제형을 단정하거나 일부 제형만 적었습니다. 같은 성분의 허가 품목 전체(원래 수집 규칙으로 집계된 품목; 식품의약품안전처 품목허가 상세 자료 2026-03과 현행 nedrug 허가 목록)의 제형으로 확인해 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201f-sulfamethoxazole-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 결막염(유행성 안염), 다래끼, 안검염(눈꺼풀의 짓무름), 눈의 가려움증 |
| 예측 신규 적응증 | 급성 전염성 결막염 (Acute Contagious Conjunctivitis) |
| TxGNN 예측 점수 | 0.9963 |
| 근거 수준 | L5 (모델 예측 중심, 직접 효능을 검증한 연구 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 17건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Sulfamethoxazole의 작용 기전(비공식 번역): “세균 디히드로프테로산 합성효소 억제제”. 영어 원문: "Bacterial dihydropteroate synthase inhibitor" ([ChEMBL CHEMBL443 (sulfamethoxazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL443), CC BY-SA 3.0; 확인일 2026-11-19). 다만 Sulfamethoxazole은 설폰아마이드계 항균제로, 세균의 디하이드로프테로에이트 합성효소(dihydropteroate synthase)를 억제해 엽산 합성을 차단하는 것으로 알려져 있습니다. 이 기전은 급성 전염성 결막염의 가장 흔한 원인인 세균성 결막염, 특히 소아 환자에 적용될 수 있습니다.

다만 이 예측은 새로운 적응증이라기보다 이미 허가된 결막염(유행성 안염) 적응증과 크게 겹칩니다. 또한 전염성 결막염 중 바이러스성 결막염은 항균제로 치료되지 않으므로, 원인 병원체에 따라 효과가 달라질 수 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [31788487](https://pubmed.ncbi.nlm.nih.gov/31788487/) | 2019 | 코호트(후향적) | Medical Hypothesis, Discovery & Innovation Ophthalmology Journal | 그리스 서부 소아 급성 세균성 결막염의 세균 분포와 항균제 감수성 분석. Sulfamethoxazole의 효능을 직접 검증한 연구는 아니며 간접 근거임 |

<!-- review:begin kr-lt-20261225-sulfamethoxazole-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Sulfamethoxazole을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05199324](https://clinicaltrials.gov/study/NCT05199324) | Early Oral Switch for Uncomplicated Gram-negative Bacteraemia | Phase 4 | Completed | 720 | Seoul National University Bandang Hospital · Samsung Medical Center | 2022-06-03 – 2026-07-23 |
| [NCT01599806](https://clinicaltrials.gov/study/NCT01599806) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 641 | Research Site | 2012-10 – 2014-08 |
| [NCT01595438](https://clinicaltrials.gov/study/NCT01595438) | Ceftazidime-Avibactam Compared With Doripenem Followed by Oral Therapy for Hospitalized Adults With Complicated UTIs (Urinary Tract Infections) | Phase 3 | Completed | 598 | Research Site | 2012-10 – 2014-08 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-sulfamethoxazole-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201604969 | 시크린원점안액 | 황색 투명 용기에 든 무색 내지 약간 미황색의 투명한 점안액 | 조아제약(주) | — | 유효 |
| 201907942 | 미안케어점안액 | 황색 투명 용기에 든 무색 내지 약간 미황색의 투명한 점안액 | 대우제약(주) | — | 유효 |
| 201204333 | 티나케어점안액 | 무색 내지 약간 미황색의 투명한 액이 황색의 투명한 플라스틱용기에 든 점… | 한솔신약(주) | — | 유효 |
| 201701734 | 클로안에스큐점안액 | 무색 내지 약간 미황색의 투명한 액이 황색의 투명한 플라스틱용기에 든 점… | 유니메드제약(주) | — | 유효 |
| 200612120 | 아이케어점안액 | 무색 내지 약간 미황색의 투명한 액이 황색의 투명한 플라스틱용기에 든 점… | (주)바이넥스 | — | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-sulfamethoxazole-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Sulfamethoxazole의 자료에는 허가 20건이 있고, 그중 17건이 유효하며 3건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M203443]아미노카프로산\|[M256386]글리시리진산이칼륨\|[M040283]설파메톡사졸\|[M223211]클로르페니라민말레산염 | 14 |
| 주성분 (MFDS 원문) | [M203443]아미노카프로산\|[M256386]글리시리진산이칼륨\|[M040283]설파메톡사졸\|[M102908]타우린 | 1 |
| 주성분 (MFDS 원문) | [M051623]트리메토프림\|[M040283]설파메톡사졸 | 1 |
| 주성분 (MFDS 원문) | [M256386]글리시리진산이칼륨\|[M102908]타우린\|[M081371]설파메톡사졸나트륨\|[M223211]클로르페니라민말레산염 | 1 |
| 업체 | 유니메드제약(주) | 2 |
| 업체 | 조아제약(주) | 1 |
| 업체 | 대우제약(주) | 1 |
| 업체 | 태극제약(주) | 1 |
| 업체 | 한솔신약(주) | 1 |
| 업체 | 그 밖에 11종 | 11 |
| 제형 구성 | 복합제 | 17 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 17건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-sulfamethoxazole-1 -->

## 안전성 고려사항

- **금기 관련 지식그래프 정보** (허가사항 문구가 아닌 TxGNN 지식그래프 기반): 포르피린증, 신장 질환·신부전, 간 질환, 담낭 질환, 혈소판감소증, 호중구감소증, 무과립구증, G6PD 결핍, 엽산결핍성 빈혈, 사구체신염, 요독증 등이 연관 질환으로 나타납니다. 이는 주로 전신 투여 시 해당되는 정보로, 점안제에 그대로 적용되는지는 허가사항 확인이 필요합니다.
- **약물 상호작용**: 총 100건이 확인되었으며, 일부 예시는 다음과 같습니다.
  - 중등도(Moderate): 설포닐유레아계 혈당강하제(Chlorpropamide, Glimepiride, Glipizide, Glyburide, Acetohexamide), 인슐린 제제(human, aspart, degludec, detemir, glargine, glulisine), Balsalazide, Picosulfuric acid
  - 경미(Minor): Famotidine, Clarithromycin, Dolasetron, Palonosetron, Granisetron, Cisapride

  이 상호작용은 주로 전신 투여에 관련된 것으로 보이며, 점안 투여 시의 임상적 의미는 제한적일 수 있습니다.

허가사항의 경고 및 주의사항은 별도로 확인해야 합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측된 적응증은 이미 허가된 결막염 적응증과 대부분 겹쳐 새로운 재창출 가치가 제한적입니다. 직접적인 임상시험이 없고 문헌도 간접 근거 1편뿐이어서, 추가 평가를 진행할 만한 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기)의 확보와 분석
- 상세한 작용 기전(MOA) 데이터 확인
- 기존 허가 적응증과 예측 적응증의 범위 차이 정의 (세균성과 바이러스성 결막염 구분 포함)
- Sulfamethoxazole 점안제의 급성 전염성 결막염 효능을 직접 평가한 임상 또는 관찰 연구 근거

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL443 (sulfamethoxazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL443) |
| 2026-12-01 | 제형: 점안액 외에 복합 정제·주사제 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 17건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

