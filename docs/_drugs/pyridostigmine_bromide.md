---
layout: default
title: Pyridostigmine Bromide
parent: 모델 예측만 (L5)
nav_order: 794
evidence_level: L5
indication_count: 4
drugbank_id: DB00545
monitor_inn: "Pyridostigmine"
predicted_indications: ["autoimmune disease of peripheral nervous system", "disease of receptor activity", "hypersplenism (disease)", "atypical hemolytic-uremic syndrome with B factor anomaly"]
last_modified_at: 2026-12-19
description: "Pyridostigmine Bromide: 예측 신규 적응증 말초신경계 자가면역질환 (autoimmune disease of peripheral nervous system) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Pyridostigmine Bromide
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **4** 건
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

## Pyridostigmine Bromide: 말초신경계 자가면역질환 (autoimmune disease of peripheral nervous system)
{: .text-alpha }

## 한 문장 요약

Pyridostigmine Bromide는 가역적 아세틸콜린에스테라제 억제제입니다.
TxGNN 모델은 **말초신경계 자가면역질환(autoimmune disease of peripheral nervous system)**에 효과가 있을 수 있다고 예측하며, 현재 임상시험 등록은 없고 **20편의 문헌**(대부분 리뷰와 증례 보고)이 이 방향을 간접적으로 지지합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199902012/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200805220/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199702369/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199500172/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501416/EE);  |
| 예측 신규 적응증 | 말초신경계 자가면역질환 (autoimmune disease of peripheral nervous system) |
| TxGNN 예측 점수 | 0.9975 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 8건 / 전체 9건) |
| 허가증 수 | 9건 (유효 8건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Pyridostigmine Bromide 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “피리도스티그민 브롬화물 경구용액은 콜린에스테라아제에 의한 아세틸콜린의 분해를 억제하여 신경근 접합부에서 신경 자극의 보다 자유로운 전달을 가능하게 한다. 피리도스티그민은 네오스티그민(Prostigmine TM )의 유사체이나, 임상적으로 유의한 특정 측면에서 이와 다르다. 예를 들어, 피리도스티그민은 더 긴 작용 지속시간과 더 적은 위장관 부작용을 특징으로 한다.” 영어 원문: "Pyridostigmine bromide oral solution inhibits the destruction of acetylcholine by cholinesterase and thereby permits freer transmission of nerve impulses across the neuromuscular junction. Pyridostigmine is an analog of neostigmine (Prostigmine TM ), but differs from it in certain clinically significant respects; for example, pyridostigmine is characterized by a longer duration of action and fewer gastrointestinal side effects." ([DailyMed: Pryidostigmine Bromide (pyridostigmine bromide) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=beda905e-005a-439d-ac74-92db4e269780), 버전 2022-09-07; 확인일 2026-12-19). 알려진 약리에 따르면 Pyridostigmine은 아세틸콜린 분해 효소를 가역적으로 억제하여 신경근접합부의 아세틸콜린 이용 가능성을 높입니다. 이는 자가항체로 아세틸콜린 수용체 기능이 떨어지는 신경근 질환(중증근무력증의 AChR형·MuSK형, 람베르트-이튼 근무력 증후군 등)에서 신호 전달을 보완할 수 있습니다.

제공된 문헌은 주로 중증근무력증과 관련 증후군에 대한 리뷰, 증례 보고, 관찰 연구입니다. 다만 중증근무력증은 이 약의 이미 확립된 표준 치료 영역이므로, 이 예측은 진정한 의미의 재창출 신호라기보다 기존 사용을 반영한 것으로 보입니다. 또한 MuSK 양성 근무력증은 콜린에스테라제 억제제에 반응이 나쁘거나 내약성이 낮을 수 있습니다.

근거 수준은 예측된 질환 범주 자체("말초신경계 자가면역질환")를 직접 연구한 임상시험이나 문헌이 확인되지 않아 L5로 판정했습니다. 문헌은 개별 질환(중증근무력증 등)이나 관련 기전을 다루고 있습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [38494283](https://pubmed.ncbi.nlm.nih.gov/38494283/) | 2024 | Review | Handb Clin Neurol | 중증근무력증의 병태생리, 진단, 치료 개관 |
| [27704496](https://pubmed.ncbi.nlm.nih.gov/27704496/) | 2016 | Review | Semin Neurol | 중증근무력증에서 AChR 감소와 자가항체의 역할 |
| [34291446](https://pubmed.ncbi.nlm.nih.gov/34291446/) | 2021 | Review | Rev Neurol | 람베르트-이튼 근무력 증후군의 조기 진단과 증상 치료 |
| [29381222](https://pubmed.ncbi.nlm.nih.gov/29381222/) | 2018 | Review | Ann N Y Acad Sci | 선천성 근무력 증후군 치료 전략, pyridostigmine 포함 |
| [25159928](https://pubmed.ncbi.nlm.nih.gov/25159928/) | 2014 | Review | Curr Opin Neurol | MuSK 관련 중증근무력증의 임상·기초 특징 |
| [39590927](https://pubmed.ncbi.nlm.nih.gov/39590927/) | 2024 | Review | J Clin Neuromuscul Dis | 신경근접합부 문헌 업데이트, MuSK 중증근무력증에서 pyridostigmine의 부정적 영향 언급 |
| [22676958](https://pubmed.ncbi.nlm.nih.gov/22676958/) | 2013 | Cohort | Clin Neurol Neurosurg | 중증근무력증 환자의 교감신경 과반응성 전향 연구 |
| [33421278](https://pubmed.ncbi.nlm.nih.gov/33421278/) | 2021 | Case report | Eur J Neurol | SARS-CoV-2 감염 후 발생한 항MuSK 중증근무력증 |
| [20837310](https://pubmed.ncbi.nlm.nih.gov/20837310/) | 2010 | 증례 | Pediatr Neurol | 자가면역 자율신경절병증에 동반된 고립성 교감신경 부전 |
| [33497057](https://pubmed.ncbi.nlm.nih.gov/33497057/) | 2021 | 전향 연구 | Ideggyogy Szle | 중증근무력증 자율신경 기능 및 콜린에스테라제 억제제의 영향 |

<!-- review:begin kr-lt-20261225-pyridostigmine_bromide-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Pyridostigmine Bromide을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02171988](https://clinicaltrials.gov/study/NCT02171988) | Effect of Medical Treatment and Prognosis of Postural Orthostatic Tachycardia Syndrome (POTS) | Phase 4 | Completed | 150 | Seoul National University Hospital | 2014-03 – 2016-12 |
| [NCT02308124](https://clinicaltrials.gov/study/NCT02308124) | Treatment and Prognosis of Neurogenic Orthostatic Hypotension : A Prospective Randomized Study | Phase 4 | Completed | 87 | Seoul National University Hospital | 2014-11 – 2016-09 |
| [NCT06035757](https://clinicaltrials.gov/study/NCT06035757) | The Occurrence of Emergence Agitation in Pediatric Strabismus Surgery | Phase 4 | Completed | 76 | Konkuk University Medical Center | 2023-12-01 – 2026-03-13 |
| [NCT06962007](https://clinicaltrials.gov/study/NCT06962007) | Sugammadex-Induced Clenching During Neuromuscular Blockade Reversal | N/A | Completed | 240 | Wonkwang University hospital | 2025-07-01 – 2026-10-14 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 4건이 확인되었고 그중 4건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-pyridostigmine_bromide-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198501414 | 피리놀정(피리도스티그민브롬화물)(수출용) | 흰색의 원형정제 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501414/EE) | 유효 |
| 198501416 | 피리놀주사(피리도스티그민브롬화물) | 무색 투명한 액체가 들어 있는 갈색 앰플 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198501416/EE) | 유효 |
| 198900835 | 피리도민주(피리도스티그민브롬화물) | 무색투명한 액이든 갈색앰플 | 삼천당제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900835/EE) | 유효 |
| 199500172 | 이연피리도스티그민브롬화물주사 | 무색 투명한 액체가 들어있는 갈색 앰플 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199500172/EE) | 유효 |
| 199702369 | 피그민주사(피리도스티그민브롬화물) | 무색투명한 액체가 든 갈색앰플 | 하나제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199702369/EE) | 유효 |

위 표는 허가 9건 중 5건입니다.

<!-- licenses:end -->

이 외에 수출용 정제 3건(피롤정, 브리민정, 피리놀정)이 유효 상태이며, 스그민주사 1건은 취소되었습니다.

<!-- review:begin kr-lf-20261225-pyridostigmine_bromide-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pyridostigmine Bromide의 자료에는 허가 9건이 있고, 그중 8건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223331]피리도스티그민브롬화물 | 6 |
| 주성분 (MFDS 원문) | [M070532]브롬화피리도스티그민 | 1 |
| 주성분 (MFDS 원문) | [M222564]피리도스티그민브롬화물 | 1 |
| 업체 | 명문제약(주) | 2 |
| 업체 | 고려제약(주) | 1 |
| 업체 | 한국코러스(주) | 1 |
| 업체 | 하나제약(주) | 1 |
| 업체 | 이연제약(주) | 1 |
| 업체 | 그 밖에 2종 | 2 |
| 제형 구성 | 단일제 | 8 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 8건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pyridostigmine_bromide-1 -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측된 질환 범주 자체를 직접 다룬 임상시험이나 문헌이 없어 근거 수준은 L5입니다. 지지 문헌은 중증근무력증 등 개별 질환에 대한 리뷰와 증례 위주이며, 이는 이미 확립된 사용에 해당해 신규 재창출 근거로 보기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(국내 허가 적응증, 경고, 금기) 확인: 허가 문서에서 안전성 정보 추출
- 작용 기전 데이터 보완 (DrugBank 등)
- 대상 질환 범위를 구체화(예: 중증근무력증의 항체 아형별)하고 직접 연구 근거 확보
- MuSK 양성 환자에서의 반응 저하 및 내약성 문제 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Pryidostigmine Bromide (pyridostigmine bromide) prescribing information, Rising Pharma Holdings, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=beda905e-005a-439d-ac74-92db4e269780) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 8건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 4건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

