---
layout: default
title: Cefazolin Sodium
parent: 모델 예측만 (L5)
nav_order: 202
evidence_level: L5
indication_count: 8
drugbank_id: DB01327
monitor_inn: "Cefazolin"
predicted_indications: ["infectious otitis media", "bronchitis", "middle ear disease", "chronic otitis media", "suppurative otitis media", "otosalpingitis", "non-suppurative otitis media", "allergic otitis media"]
last_modified_at: 2026-12-19
description: "Cefazolin Sodium: 예측 신규 적응증 감염성 중이염 (infectious otitis media) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Cefazolin Sodium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **8** 건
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

## Cefazolin Sodium: 감염성 중이염 (infectious otitis media)
{: .text-alpha }

## 한 문장 요약

Cefazolin Sodium은 1세대 세팔로스포린계 항생제로, 세균 세포벽 합성을 억제하는 주사제입니다.
TxGNN 모델은 **감염성 중이염(infectious otitis media)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 임상시험은 없고 문헌도 증례 보고와 관련성이 낮은 자료뿐입니다. 따라서 근거는 모델 예측 수준(L5)에 머뭅니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201002804/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600300/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200004878/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200801321/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600438/EE);  |
| 예측 신규 적응증 | 감염성 중이염 (infectious otitis media) |
| TxGNN 예측 점수 | 0.9944 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 14건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Cefazolin Sodium 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “세파졸린은 항균제이다. […] 세파졸린은 세균 세포벽 합성을 억제함으로써 작용하는 살균제이다.” 영어 원문: "Cefazolin is an antibacterial drug. […] Cefazolin is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis." ([DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4), 버전 2026-08-31; 확인일 2026-12-19). 일반적으로 알려진 바에 따르면 세파졸린은 1세대 세팔로스포린으로, 페니실린 결합 단백질(PBP)에 결합해 세균 세포벽 합성을 억제합니다. 이 기전은 포도球菌과 연쇄球菌 같은 그람 양성 球菌에 대한 활성과 연결됩니다.

세균성 중이염에서 이 두 균이 원인이 될 수 있으므로 기전상 적용 가능성은 있습니다. 다만 중이염의 주요 원인균인 인플루엔자균(*Haemophilus influenzae*)과 *Moraxella catarrhalis*에는 활성이 제한적입니다. 또한 세파졸린은 주사제만 허가되어 있어 외래에서 흔한 중이염 치료에는 실용성이 떨어집니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

이 예측 질환과 관련해 확인된 문헌은 아래 2편이며, 두 편 모두 직접적인 근거로 보기 어렵습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39567876](https://pubmed.ncbi.nlm.nih.gov/39567876/) | 2025 | 증례 보고 | Annals of Otology, Rhinology, and Laryngology | 급성 중이염의 합병증인 소아 그라데니고 증후군에서 ceftazidime과 cefazolin 병용 경험적 치료를 보고했습니다. 세파졸린 단독 기여도는 분리할 수 없습니다. |
| [3742953](https://pubmed.ncbi.nlm.nih.gov/3742953/) | 1986 | 고찰 | Clinical Pharmacy | 스티븐스-존슨 증후군 관리에 관한 증례 및 문헌 고찰로, 이 적응증과는 관련이 없습니다. |

<!-- review:begin kr-lt-20261225-cefazolin_sodium-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Cefazolin Sodium을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT05199324](https://clinicaltrials.gov/study/NCT05199324) | Early Oral Switch for Uncomplicated Gram-negative Bacteraemia | Phase 4 | Completed | 720 | Seoul National University Bandang Hospital · Samsung Medical Center | 2022-06-03 – 2026-07-23 |
| [NCT01503606](https://clinicaltrials.gov/study/NCT01503606) | Duration of Antibiotics Treatment With Cefazolin and Clarithromycin in Women With Preterm Premature Rupture of Membrane | Phase 3 | Completed | 151 | Samsung Medical center, Sungkyunkwan University School of Medicine | 2011-10 – 2021-12 |
| [NCT01401179](https://clinicaltrials.gov/study/NCT01401179) | Antibiotics Study in Preterm Premature Rupture of the Membranes | Phase 3 | Completed | 101 | Samsung Medical center | 2005-04 – 2010-04 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 3건이 확인되었고 그중 3건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-cefazolin_sodium-1 -->

## 한국 시판 정보

허가 목록은 일부만 제시된 것일 수 있습니다. 목록의 허가 적응증 항목에는 문서 링크만 기록되어 있어 적응증 텍스트는 확인되지 않았습니다. 아래는 유효 허가 중 5건입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198300066 | 종근당세파졸린주1그램(세파졸린나트륨)(수출명:씨졸주1그램,라세나졸린주1그램,오리안트주1그램) | 흰색-황색을 띤 흰색 결정, 결정성 가루 또는 덩어리가 든 바이알 주사제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198300066/EE) | 유효 |
| 198300067 | 종근당세파졸린주500밀리그램(세파졸린나트륨)(수출명:씨졸주500밀리그램,라세나졸린주500밀리그램) | 흰색-황색을 띤 흰색 결정, 결정성 가루 또는 덩어리가 든 바이알 주사제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198300067/EE) | 유효 |
| 200004878 | 세졸린주1g(세파졸린나트륨)(수출용) | 백색∼엷은 황백색의결정 또는 결정성 가루가 충진된 무색 바이알제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200004878/EE) | 유효 |
| 200200155 | 종근당세파졸린주2그램(세파졸린나트륨)(수출명:라세나졸린주2그램) | 흰색-황색을 띤 흰색 결정, 결정성 가루 또는 덩어리가 충진된 무색 투명… | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200200155/EE) | 유효 |
| 200600300 | 인터메딕세파졸린주1g(수출용)(수출명:CBIFUZONInj.) | 백색-엷은 황백색의 결정 또는 결정성 분말이 들어있는 무색 투명한 바이알 | 천우신약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600300/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-cefazolin_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cefazolin Sodium의 자료에는 허가 20건이 있고, 그중 14건이 유효하며 6건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M020059]세파졸린나트륨 | 14 |
| 업체 | 한국코러스(주) | 3 |
| 업체 | (주)종근당 | 3 |
| 업체 | (주)경보제약 | 2 |
| 업체 | 일동제약(주) | 2 |
| 업체 | 천우신약(주) | 1 |
| 업체 | 그 밖에 3종 | 3 |
| 제형 구성 | 단일제 | 14 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 14건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cefazolin_sodium-1 -->

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 감염성 중이염을 직접 연구한 임상시험이 없고, 문헌도 세파졸린 단독 효과를 판단할 수 없는 증례 보고와 무관한 자료뿐이라 근거 수준은 L5입니다.
- 중이염의 주요 원인균에 대한 활성이 제한적이고 주사제만 있어, 모델 점수가 높아도 실제 적용성은 불확실합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 약물 상호작용) 확보: 현재 안전성 자료가 없어 안전성 검토를 진행할 수 없습니다.
- 작용 기전 상세 데이터 보완
- 중이염 원인균에 대한 세파졸린 감수성 자료와 다른 항생제 대비 비교 근거
- 소아 중이염 환자에서 주사제 사용의 타당성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 14건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 3건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

