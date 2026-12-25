---
layout: default
title: Terlipressin
parent: 모델 예측만 (L5)
nav_order: 730
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Terlipressin"
predicted_indications: ["open-angle glaucoma", "primary hereditary glaucoma", "pulmonary hypertension", "kyphoscoliotic heart disease", "esotropia", "glaucoma 1, open angle", "headache disorder"]
description: "Terlipressin: 예측 신규 적응증 Open-angle glaucoma (근거 수준 L5). 기존 적응증: 식도정맥류 출혈, 제1형 간신증후군"
---

# Terlipressin
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **7** 건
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

## Terlipressin: Open-angle glaucoma
{: .text-alpha }

## 한 문장 요약

Terlipressin은 한국에서 주사제로 시판 중인 혈관수축 약물입니다. 근거가 실제로 존재하는 후보는 **폐고혈압(Pulmonary Hypertension)**이며, 이에 대해 **임상시험 0건**과 **문헌 20편**(그중 관련성이 있는 것은 소규모 혈역학 연구와 증례 보고 위주)이 확인되었습니다.

> 참고: 순위 1위인 개방각 녹내장(open-angle glaucoma, 예측 점수 0.9978)은 임상시험과 문헌이 모두 없는 모델 예측뿐입니다. 이 보고서는 근거가 가장 풍부한 3위 폐고혈압(예측 점수 0.9956)을 중심으로 평가하고, 나머지 후보는 마지막에 간략히 정리했습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 식도정맥류 출혈, 제1형 간신증후군 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402420/EE)) |
| 예측 신규 적응증 | Open-angle glaucoma |
| TxGNN 예측 점수 | 0.9978 |
| 근거 수준 | L5 (폐고혈압) / L5 (녹내장 등 나머지) |
| 한국 시판 현황 | 시판 중 (유효 허가 4건 / 전체 4건) |
| 허가증 수 | 4건 (유효 4건) |
| 권장 결정 | Hold (폐고혈압은 후속 연구 질문으로 유지 가능) |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Terlipressin 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “테를리프레신은 바소프레신 V 2 수용체에 비해 바소프레신 V 1 수용체에 대해 2배의 선택성을 갖는 합성 바소프레신 유사체이다. 테를리프레신은 라이신-바소프레신의 전구약물로 작용할 뿐만 아니라 그 자체로도 약리학적 활성을 갖는다.” 영어 원문: "Terlipressin is a synthetic vasopressin analogue with twice the selectivity for vasopressin V 1 receptors versus V 2 receptors. Terlipressin acts as both a prodrug for lysine-vasopressin, as well as having pharmacologic activity on its own." ([DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354), 버전 2026-10-23; 확인일 2026-11-19). 알려진 정보에 따르면 Terlipressin은 V1 수용체를 선호하는 바소프레신 유사체로, 전신 혈관수축 작용을 합니다. 간경변 환자의 간신증후군과 문맥압 항진 관련 합병증에 쓰이는 약물입니다.

폐고혈압의 경우, 일부 소규모 연구에서 Terlipressin이 전신 혈관은 수축시키면서 폐혈관 저항은 낮추거나 유지하는 차별적 효과를 보였습니다. 간경변 환자에서 폐동맥압이 개선되었다는 보고(PMID 22893473, 21733953)와 신생아 지속성 폐고혈압에서 구조 요법으로 사용한 증례(PMID 32999121)가 있습니다. 다만 근거는 대부분 생리학적 관찰이고 간경변 환경에 치우쳐 있습니다.

반면 녹내장, 사시(esotropia), 갑상선기능항진증 등 다른 예측 후보는 기전적 연결고리가 확인되지 않습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

폐고혈압 후보에서 관련성이 있는 문헌만 선별했습니다. 문맥압 항진(portal hypertension)을 다룬 문헌은 다른 질환이므로 제외했습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [22893473](https://pubmed.ncbi.nlm.nih.gov/22893473/) | 2012 | 코호트/혈역학 연구 | Hepatobiliary & Pancreatic Diseases International | 폐고혈압을 동반한 간경변 환자 7명에서 첫 투여(2 mg) 후 폐혈관 저항 감소 |
| [21733953](https://pubmed.ncbi.nlm.nih.gov/21733953/) | 2012 | 혈역학 연구 | Angiology | 간경변 및 폐고혈압 환자에서 폐와 전신 혈역학에 대한 차별적 효과 |
| [18280605](https://pubmed.ncbi.nlm.nih.gov/18280605/) | 2008 | 증례 보고 | Journal of Hepatology | 문맥폐고혈압 환자에서 1주간 투여 후 폐동맥압 유의하게 감소 |
| [15259082](https://pubmed.ncbi.nlm.nih.gov/15259082/) | 2004 | 심초음파 연구 | World J Gastroenterol | 간경변 환자에서 수축기 폐동맥압에 대한 효과 평가 |
| [32999121](https://pubmed.ncbi.nlm.nih.gov/32999121/) | 2020 | 증례 보고 | Indian Pediatrics | 미숙아의 지속성 폐고혈압과 난치성 쇼크에 구조 요법으로 사용 |
| [21292065](https://pubmed.ncbi.nlm.nih.gov/21292065/) | 2011 | 증례 보고 | Journal of Pediatric Surgery | 선천성 횡격막 탈장 신생아의 난치성 폐고혈압에 구조 요법 |
| [19624374](https://pubmed.ncbi.nlm.nih.gov/19624374/) | 2009 | 증례 보고 | Paediatric Anaesthesia | 선천성 횡격막 탈장의 중증 폐고혈압에서 Terlipressin의 역할 |
| [30971593](https://pubmed.ncbi.nlm.nih.gov/30971593/) | 2019 | 임상 연구 | Annals of Cardiac Anaesthesia | 폐고혈압 환자의 심장수술에서 밀리논 유발 저혈압에 Terlipressin과 노르에피네프린 비교 |
| [34179513](https://pubmed.ncbi.nlm.nih.gov/34179513/) | 2021 | 체계적 문헌고찰 프로토콜 | BMJ Paediatrics Open | 미숙아에서 바소프레신·Terlipressin의 효능과 안전성 검토 계획 |

<!-- review:begin kr-lt-20261225-terlipressin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Terlipressin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00966355](https://clinicaltrials.gov/study/NCT00966355) | Comparison of Terlipressin, Somatostatin, and Octreotide for Control of Variceal Bleeding | Phase 4 | Completed | 1034 | Korea University Anam Hospital | 2006-09 – 2010-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-terlipressin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201402420 | 테리핀에스주(테를리프레신아세트산염) | 무색투명한 앰플에 든 무색투명한 주사액 | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201402420/EE) | 유효 |
| 200302307 | 테리핀주(테를리프레신아세트산염) | 백색의 동결건조분말을 함유하는 무색투명한 유리바이알과 무색투명한 용제를… | 한림제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200302307/EE) | 유효 |
| 200708881 | 레메스팁1.0주사액(테를리프레신아세트산염) | 무색투명한 앰플에 든 무색투명한 주사액 | 한국페링제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200708881/EE) | 유효 |
| 199604918 | 글라이프레신1밀리그램(테를리프레신아세트산염) | 흰색의 가루가 든 무색투명한 유리 바이알 및 무색투명한 액이 든 무색투명… | 한국페링제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199604918/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-terlipressin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Terlipressin의 자료에는 허가 4건이 있고, 그중 4건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M251217]테를리프레신아세트산염 | 4 |
| 업체 | 한림제약(주) | 2 |
| 업체 | 한국페링제약(주) | 2 |
| 제형 구성 | 단일제 | 4 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 4건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-terlipressin-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

참고로 폐고혈압 후보와 관련해, 간신증후군 사용 시 허혈성 사건과 호흡부전이 보고되어 있으므로 폐혈관 질환에 적용하기 전에 신중한 평가가 필요합니다. 두통도 알려진 이상반응이어서 두통 질환 후보에는 오히려 주의가 필요합니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
폐고혈압만 소규모 혈역학 연구와 증례 보고(L3)가 있으나, 대규모 임상시험이 없고 간경변 환자에 치우쳐 있어 아직 진행 결정을 내리기 어렵습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증) 확보: 현재 안전성 데이터가 비어 있어 안전성 1차 심사를 진행할 수 없음
- 상세한 약물 작용 기전(MOA) 데이터 보완
- 폐고혈압에 대한 전향적 임상시험 설계 및 허혈성 사건·호흡부전 위험 평가
- 폐고혈압 외 후보(녹내장 등)는 기전적 근거가 확보되기 전까지 우선순위에서 제외

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Terlivaz (terlipressin) prescribing information, Keenova Hospital Products Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3a35b86c-f451-4fac-8499-43019e4da354) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 4건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

