---
layout: default
title: Caspofungin Acetate
parent: 모델 예측만 (L5)
nav_order: 198
evidence_level: L5
indication_count: 1
drugbank_id: DB00520
monitor_inn: "Caspofungin"
predicted_indications: ["gastrin secretion abnormality"]
last_modified_at: 2026-12-19
description: "Caspofungin Acetate: 예측 신규 적응증 가스트린 분비 이상 (gastrin secretion abnormality) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Caspofungin Acetate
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

## Caspofungin Acetate: 가스트린 분비 이상 (gastrin secretion abnormality)
{: .text-alpha }

## 한 문장 요약

Caspofungin Acetate는 진균 세포벽 합성을 억제하는 에키노칸딘계 항진균제입니다.
TxGNN 모델은 **가스트린 분비 이상(gastrin secretion abnormality)**에 효과가 있을 수 있다고 예측했으나, 현재 이를 직접 뒷받침하는 임상시험이나 문헌은 **없습니다**.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202001388/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201908057/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109143/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202500324/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202001389/EE);  |
| 예측 신규 적응증 | 가스트린 분비 이상 (gastrin secretion abnormality) |
| TxGNN 예측 점수 | 0.9944 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 8건 / 전체 8건) |
| 허가증 수 | 8건 (유효 8건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Caspofungin Acetate 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “카스포펀진은 에키노칸딘계 항진균제이다. […] 에키노칸딘계 약물인 카스포펀진은 감수성 Aspergillus 종 및 Candida 종의 세포벽 필수 구성성분인 베타 (1,3)-D-글루칸의 합성을 억제한다. 베타 (1,3)-D-글루칸은 포유류 세포에는 존재하지 않는다.” 영어 원문: "Caspofungin is an echinocandin antifungal drug. […] Caspofungin, an echinocandin, inhibits the synthesis of beta (1,3)-D-glucan, an essential component of the cell wall of susceptible Aspergillus species and Candida species. Beta (1,3)-D-glucan is not present in mammalian cells." ([DailyMed: Cancidas (caspofungin acetate) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bad23a6-09a6-4194-9182-093ed61bc71c), 버전 2024-10-11; 확인일 2026-12-19). 일반적으로 알려진 바에 따르면 caspofungin은 진균의 beta-(1,3)-D-glucan 합성효소를 억제하여 세포벽 합성을 방해하는 에키노칸딘계 약물입니다.

사람 세포에는 이 표적이 없으며, 이 약물을 가스트린 조절, 위 G세포 기능, 위산 분비와 연결하는 알려진 경로도 없습니다. 따라서 기전적 연관성은 확립되어 있지 않습니다.

0.9944라는 높은 예측 점수는 모델의 계산 결과일 뿐이며, 기전·전임상·임상 자료의 뒷받침이 없습니다. 점수가 높다는 사실만으로 타당성이 입증된 것은 아닙니다.

<!-- review:begin kr-lt-20261225-caspofungin_acetate-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Caspofungin Acetate을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05421858](https://clinicaltrials.gov/study/NCT05421858) | A Phase 3 Efficacy and Safety Study of Fosmanogepix for the Treatment of Adult Participants With Candidemia and/or Invasive Candidiasis. | Phase 3 | Recruiting | 450 | Kyungpook National University Hospital · Severance Hospital, Yonsei University Health System · Samsung Medical Center 외 1곳 | 2024-12-11 – 2028-01-30 |
| [NCT03667690](https://clinicaltrials.gov/study/NCT03667690) | Study of Rezafungin Compared to Caspofungin in Subjects With Candidemia and/or Invasive Candidiasis | Phase 3 | Completed | 199 | Wonju Severance Christian Hospital · Dong-A University Hospital · Severance Hospital, Yonsei University Health System 외 3곳 | 2018-10-07 – 2021-10-07 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-caspofungin_acetate-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200109143 | 칸시다스주50밀리그램(카스포펀진아세테이트) | 동결건조된 백색 내지 미백색의 고형의 가루 또는 덩어리가 충진된 무색투명… | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109143/EE) | 유효 |
| 200109144 | 칸시다스주70밀리그램(카스포펀진아세테이트) | 동결건조된 백색 내지 미백색의 고형의 가루 또는 덩어리가 충진된 무색투명… | 한국엠에스디(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200109144/EE) | 유효 |
| 201908057 | 펜믹스카스포펀진아세테이트주50밀리그램 | 흰색 또는 미백색의 고형 덩어리가 무색투명한 유리 바이알에 들어 있고 사… | (주)펜믹스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201908057/EE) | 유효 |
| 201908058 | 펜믹스카스포펀진아세테이트주70밀리그램 | 흰색 또는 미백색의 고형 덩어리가 무색투명한 유리 바이알에 들어 있고 사… | (주)펜믹스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201908058/EE) | 유효 |
| 202001388 | 카스펀주70밀리그램(카스포펀진아세테이트) | 흰색 또는 미백색의 고형 덩어리가 무색투명한 유리 바이알에 들어 있고 사… | 삼천당제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202001388/EE) | 유효 |

위 표는 허가 8건 중 5건입니다.

<!-- licenses:end -->

위 목록은 주요 5건만 나열한 것이며, 전체 허가증은 8건입니다.

<!-- review:begin kr-lf-20261225-caspofungin_acetate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Caspofungin Acetate의 자료에는 허가 8건이 있고, 그중 8건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M250814]카스포펀진아세테이트 | 7 |
| 주성분 (MFDS 원문) | 카스포펀진아세테이트 | 1 |
| 업체 | 삼천당제약(주) | 2 |
| 업체 | (주)펜믹스 | 2 |
| 업체 | 한국엠에스디(주) | 2 |
| 업체 | 한림제약(주) | 2 |
| 제형 구성 | 단일제 | 8 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 8건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-caspofungin_acetate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
가스트린 분비 이상에 대한 직접적인 임상시험이나 문헌이 없고 기전적 연관성도 확립되어 있지 않아, 모델 예측만 존재하는 L5 수준입니다. 현 단계에서 재창출을 추진할 근거가 부족합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기) 확보 및 안전성 검토
- 상세한 작용 기전 데이터 확보
- 가스트린 분비 조절과의 생물학적 연관성을 검증하는 전임상 연구
- 해당 질환을 직접 다룬 임상시험 또는 문헌 탐색

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cancidas (caspofungin acetate) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bad23a6-09a6-4194-9182-093ed61bc71c) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 8건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

