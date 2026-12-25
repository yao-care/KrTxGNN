---
layout: default
title: Atosiban
parent: 모델 예측만 (L5)
nav_order: 99
drugbank_id: DB09059
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Atosiban: 예측 신규 적응증 원발성 유전성 녹내장 (primary hereditary glaucoma) (근거 수준 L5). 기존 적응증: 다음 경우에 해당하는 임부의 조산방지 - 최소 30초간 유지되는 주기적인 자궁수축이 30분당 4회 이상의…"
monitor_inn: "Atosiban"
predicted_indications: ["primary hereditary glaucoma", "open-angle glaucoma", "congenital hypotrichosis milia", "alopecia", "hypotrichosis simplex of the scalp", "vascular disease", "diffuse alopecia areata", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "visceral calciphylaxis"]
---

# Atosiban
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **10** 건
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

## Atosiban: 조기진통(자궁수축 억제)에서 원발성 유전성 녹내장으로
{: .text-alpha }

## 한 문장 요약

Atosiban은 옥시토신/바소프레신 수용체 길항제로, 임신 중 조기진통 시 자궁수축을 억제하는 데(tocolytic) 사용되는 약물입니다.
TxGNN 모델은 **원발성 유전성 녹내장(primary hereditary glaucoma)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 지지하는 **임상시험은 0건, 문헌도 0편**입니다.
모델 예측 점수만 있고 실제 근거가 없어 연구 초기 가설 단계로 보아야 합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 다음 경우에 해당하는 임부의 조산방지 - 최소 30초간 유지되는 주기적인 자궁수축이 30분당 4회 이상의 빈도로발생한 경우 - 1-3㎝가량 경부가 확장되어 있고 (초산인 경우에는 0-3㎝), 50% 이상의 소실을 보이는 경우 - 18세 이상 - 임신주수 24-33주 - 태아의 심박이… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201506826/EE)) |
| 예측 신규 적응증 | 원발성 유전성 녹내장 (primary hereditary glaucoma) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 4건) |
| 허가증 수 | 4건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전(MOA) 데이터는 확보되어 있지 않습니다. 약리학 자료에 따르면 Atosiban은 펩타이드 약물로, 옥시토신 수용체(OXTR)와 바소프레신 V1A, V1B, V2 수용체에 결합합니다. 유럽의약품청(EMA) 등에서는 임신 24~33주 임산부의 조기분만 지연에 승인되어 있으나, 미국 FDA 승인은 없습니다.

기존 적응증(자궁수축 억제)과 녹내장 사이에는 데이터상 확인되는 직접적인 기전 연결이 없습니다. 옥시토신/바소프레신 수용체 조절이 안압에 영향을 줄 가능성은 현재로서는 추측에 불과합니다. 높은 점수는 TxGNN 모델(딥러닝)에서 나온 것으로, 모델이 학습한 관련 질환 간 유사성을 반영할 수 있으며 생물학적 근거는 아닙니다.

참고로 같은 예측 목록의 다른 질환(탈모, 알로페시아, 혈관질환 등)도 점수가 비슷하게 높습니다. 이 중 혈관질환(rank 6)만 간접 문헌 15편이 확인되었으나, 대부분 옥시토신의 심장 보호 효과를 다룬 전임상(래트) 연구이며 Atosiban 자체를 시험한 연구는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-atosiban-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Atosiban을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02292784](https://clinicaltrials.gov/study/NCT02292784) | Follow up Study to Assess Long Term Safety and Outcomes in Infants and Children Born to Mothers Participating in Retosiban Treatment Studies | Phase 3 | Completed | 98 | GSK Investigational Site | 2015-06-01 – 2019-09-02 |
| [NCT02292771](https://clinicaltrials.gov/study/NCT02292771) | A Randomized Study Comparing the Efficacy and Safety of Retosiban Versus Atosiban for Women in Spontaneous Preterm Labour | Phase 3 | Terminated | 97 | GSK Investigational Site | 2015-03-16 – 2017-08-25 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-atosiban-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201506826 | 트랙시반주(아토시반아세트산염) | 무색투명한 바이알에 든 무색투명한 주사액 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201506826/EE) | 유효 |
| 200109122 | 트랙토실주(아토시반아세트산염) | 무색투명한 바이알에 든 무색투명한 주사액 | 한국페링제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109122/EE) | 유효 |
| 201506135 | 아시반주사(아토시반아세트산염) | 무색투명한 바이알에 든 무색투명한 주사액 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201506135/EE) | 유효 |

위 표는 허가 4건 중 3건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-atosiban-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Atosiban의 자료에는 허가 4건이 있고, 그중 3건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M262850]아토시반아세트산염 | 3 |
| 업체 | 한림제약(주) | 1 |
| 업체 | 한국페링제약(주) | 1 |
| 업체 | 동국제약(주) | 1 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-atosiban-1 -->

## 안전성 고려사항

- **약물 상호작용(약리학적 표적)**: Atosiban은 옥시토신 수용체(OXTR), 바소프레신 V1A(AVPR1A), V1B(AVPR1B), V2(AVPR2) 수용체와 상호작용합니다. 이는 약물 간 상호작용이라기보다 약리학적 표적 정보입니다.
- **참고 신호**: 조산아에서 토코라이틱 노출과 뇌실내출혈 및 사망의 연관을 보고한 코호트 연구(PMID 30646165)가 있으나, 이는 혈관질환 예측과 관련해 검색된 간접 자료이며 Atosiban에 특정된 결과는 아닙니다.

경고 및 금기 등 그 밖의 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
원발성 유전성 녹내장에 대한 예측은 모델 점수(0.9992)뿐이며, 임상시험과 문헌이 없고 기전적 연결도 확인되지 않았습니다. 근거 수준 L5로, 현 단계에서 개발을 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(MFDS 첨부문서)에서 적응증, 경고, 금기 정보 확보 (현재 허가 문서 링크만 확인됨)
- 상세한 작용 기전(MOA) 데이터 확보 (예: DrugBank)
- 옥시토신/바소프레신 수용체와 안압 조절 또는 녹내장 병태생리 간의 연관성을 검토하는 문헌 조사 및 전임상 연구
- 주사제인 Atosiban을 안과 질환에 적용할 수 있는 투여 경로 타당성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

