---
layout: default
title: Doxycycline
parent: 모델 예측만 (L5)
nav_order: 293
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Doxycycline: 예측 신규 적응증 점상 상피성 각결막염 (Punctate Epithelial Keratoconjunctivitis) (근거 수준 L5). 기존 적응증: ○ 유효균종 리케차, 폐렴미코플라스마, 앵무병클라미디아, 재귀열균, 육아종피막성구균, 트라코마 클라미디아…"
monitor_inn: "doxycycline"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "exposure keratitis", "chronic gingivitis"]
---

# Doxycycline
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

## 독시사이클린(Doxycycline): 세균 감염 치료제에서 점상 상피성 각결막염으로
{: .text-alpha }

## 한 문장 요약

독시사이클린은 테트라사이클린계 항생제로, 한국에서 다수의 단일제 허가를 받아 시판되고 있습니다. TxGNN 모델은 **점상 상피성 각결막염(Punctate Epithelial Keratoconjunctivitis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 지지하는 **임상시험은 0건**이고 **문헌은 1편(증례 보고)**뿐입니다. 근거가 매우 제한적이므로 보류가 적절합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 리케차, 폐렴미코플라스마, 앵무병클라미디아, 재귀열균, 육아종피막성구균, 트라코마 클라미디아, 연성하감균, 콜레라균, 페스트균, 박테로이드, 브루셀라, 대장균, 엔터로박터, 인플루엔자균, 클레브시엘라, 연쇄구균,폐렴연쇄구균, 황색포도구균, 임균, 매독균, 리스테리아… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202687/EE)) |
| 예측 신규 적응증 | 점상 상피성 각결막염 (Punctate Epithelial Keratoconjunctivitis) |
| TxGNN 예측 점수 | 0.9994 (모델 순위 509위) |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Doxycycline 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “독시사이클린은 30S 리보솜 소단위에 결합하여 세균의 단백질 합성을 억제한다. 독시사이클린은 광범위한 그람양성균 및 그람음성균에 대해 정균 활성을 나타낸다.” 영어 원문: "Doxycycline inhibits bacterial protein synthesis by binding to the 30S ribosomal subunit. Doxycycline has bacteriostatic activity against a broad range of Gram-positive and Gram-negative bacteria." ([DailyMed: Doxycyclate Hyclate (doxycycline hyclate) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4dc319c1-b7ef-40e4-9e66-fb24cfdefea8), 버전 2026-07-09; 확인일 2026-11-19). 알려진 정보에 따르면 독시사이클린은 광범위 항균 활성을 가진 테트라사이클린계 항생제입니다. 클라미디아 결막염의 표준 치료 약물로 쓰이며, 이는 신규 적응증과의 연결고리가 됩니다.

문헌에 보고된 증례에서는 클라미디아 여포성 결막염을 경구 테트라사이클린 또는 독시사이클린으로 치료해 여포는 소실되었지만, 이후 양안에 점상 상피성 각막염이 재발했습니다. 즉 항생제는 근본 감염을 치료할 뿐, 점상 상피 병변 자체를 치료한다는 근거는 아닙니다. 이 연결은 간접적입니다.

테트라사이클린계는 항염증 작용과 MMP(기질금속단백분해효소) 억제 작용이 있어 안구 표면 염증에 도움이 될 가능성이 있습니다. 다만 이번 데이터에서는 이를 입증하는 자료가 없으며 추정 단계입니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [1424659](https://pubmed.ncbi.nlm.nih.gov/1424659/) | 1992 | 증례 보고 | Cornea | 클라미디아 여포성 결막염 2례에서 경구 테트라사이클린 또는 독시사이클린으로 여포는 소실되었으나, 이후 양안에 점상 상피성 각막염이 재발함 |

<!-- review:begin kr-lt-20261225-doxycycline-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Doxycycline을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07306234](https://clinicaltrials.gov/study/NCT07306234) | Doxycycline vs. Macrolide for MRMP (DOMINO) | Phase 4 | Not Yet Recruiting | 208 | Department of Pediatrics, Pusan National University School of Medicine, Pusan National University Children's Hospital, Yangsan, Republic of Korea · Department of Pediatrics, Gyeongsang National University College of Medicine, Gyeongsang National University Changwon Hospital, Changwon, Republic of Korea · Department of Pediatrics, Chosun University College of Medicine, Chosun University Hospital, Gwangju, Republic of Korea 외 10곳 | 2026-03-01 – 2029-02-28 |
| [NCT00883818](https://clinicaltrials.gov/study/NCT00883818) | Microorganism in Overactive Bladder Patients | Phase 4 | Completed | 84 | Inha University College of Medicine · Kangnam St. Mary's Hospital, The Catholic University of Korea · Asan Medical Center, Ulsan College of Medicine | 2007-01 – 2007-12 |
| [NCT00351182](https://clinicaltrials.gov/study/NCT00351182) | Controlled Trial: 5-day Course of Telithromycin Versus Doxycycline for the Treatment of Mild to Moderate Scrub Typhus | Phase 3 | Completed | 92 | Chosun University Hospital | 2005-09 – 2005-12 |
| [NCT06120140](https://clinicaltrials.gov/study/NCT06120140) | Enhanced Dermatological Care to Reduce Rash and Paronychia in Epidermal Growth Factor Receptor (EGRF)-Mutated Non-Small Cell Lung Cancer (NSCLC) Treat… | Phase 2 | Active Not Recruiting | 305 | Chungbuk National University Hospital · Gachon University Gil Medical Center · Severance Hospital Yonsei University Health System | 2024-02-16 – 2030-06-30 |
| [NCT01465802](https://clinicaltrials.gov/study/NCT01465802) | Study Of Dacomitinib (PF-00299804) In Advanced NSCLC Patients (Post Chemo Or Select First Line) To Evaluate Prophylactic Intervention On Derm And GI A… | Phase 2 | Completed | 236 | Seoul National University Hospital · Severance Hospital, Yonsei University Health System | 2011-12-26 – 2015-05-18 |
| [NCT01499225](https://clinicaltrials.gov/study/NCT01499225) | A Clinical Trial of YH14642 in Patients With Chronic Periodontal Disease | Phase 2 | Completed | 162 | Seoul National University Dental Hospital | 2011-12 |
| [NCT00568711](https://clinicaltrials.gov/study/NCT00568711) | Controlled Trial: 5-day Course of Rifampin Versus Doxycycline for the Treatment of Mild to Moderate Scrub Typhus | N/A | Completed | 476 | Chosun University Hospital | 2006-09 – 2009-12 |
| [NCT07513103](https://clinicaltrials.gov/study/NCT07513103) | Clinical Effectiveness of Tigecycline for Scrub Typhus. | N/A | Completed | 27 | Dankuk university hospital · Inha university hospital · Gyeonsang National University Hospital | 2022-11-19 – 2025-01-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 8건이 확인되었고 그중 8건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-doxycycline-1 -->

## 한국 시판 정보

주요 허가는 아래 표와 같습니다. 허가 적응증 원문은 문서 링크로만 확인됩니다.

<!-- review:begin kr-lic-20261105-doxycycline-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “총 20건의 허가증이 모두 유효하며, 그중 수출용 허가도 포함됩니다. 아래는 주요 허가 5건입니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-doxycycline-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202202687 | 독시크정50밀리그램(독시사이클린수화물) | 분홍색의 원형 정제 | (주)바이넥스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202202687/EE) | 유효 |
| 201403031 | 독시정(독시사이클린수화물) | 황색 원형의 정제 | (주)하원제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403031/EE) | 유효 |
| 201507460 | 독시엔디정(독시사이클린수화물) | 황색 원형의 정제 | (주)티디에스팜 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201507460/EE) | 유효 |
| 201802879 | 독시마이신엔정100mg(독시사이클린수화물) | 녹색의 원형 정제 | 한국휴텍스제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201802879/EE) | 취하 |
| 201406196 | 독시라마이신캡슐100mg(독시사이클린수화물) | 미황색의 분말이 충진된 상·하부 초록색의 캡슐제 | (주)씨엘팜 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201406196/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-doxycycline-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Doxycycline의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222836]독시사이클린수화물 | 9 |
| 주성분 (MFDS 원문) | [M222960]독시사이클린하이클레이트수화물 | 7 |
| 주성분 (MFDS 원문) | [M020027]독시사이클린하이클레이트 | 3 |
| 업체 | (주)바이넥스 | 1 |
| 업체 | 신풍제약(주) | 1 |
| 업체 | (주)하원제약 | 1 |
| 업체 | (주)티디에스팜 | 1 |
| 업체 | (주)휴온스 | 1 |
| 업체 | 그 밖에 14종 | 14 |
| 제형 구성 | 단일제 | 19 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-doxycycline-1 -->

## 안전성 고려사항

- **허가사항 경고·금기**: 이번 데이터에서 확인되지 않았습니다. 허가사항을 참조하세요.
- **지식그래프상 금기 질환**(허가 문서가 아닌 TxGNN 지식그래프 기준): *Clostridium difficile* 대장염, 신생아 괴사성 장염, 식도 운동이상
- **약물 상호작용**: 총 471건이 확인되었습니다. 상위 목록 중 중대(Major) 등급은 다음과 같습니다.
  - Isotretinoin
  - Acitretin
  - Aminolevulinic acid
  - 중등도(Moderate) 예: 수산화알루미늄, 아미노필린, 아목시실린, 암피실린

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 매우 높지만 임상시험이 없고, 문헌은 1992년 증례 보고 1건뿐입니다. 이 증례도 독시사이클린이 점상 상피 병변을 치료한다는 근거가 아니라 감염 치료 후 병변이 재발한 사례입니다. 현 단계에서는 모델 예측 수준의 가설로 보는 것이 적절합니다.

**진행하려면 필요한 것:**
- 점상 상피성 각결막염에 대한 독시사이클린(경구 또는 저용량 항염증 용법)의 대조 임상시험 또는 관찰 연구
- 작용 기전 데이터 보완(항염증·MMP 억제 작용이 안구 표면에서 의미 있는지 검증)
- 허가사항의 경고·금기 정보 확보(안전성 심사의 전제 조건)
- 기존 안과 표준 치료(국소 요법)와 비교한 필요성 평가

참고로, 이번 데이터에서 같은 약물의 다른 예측 적응증(예: 감염 후 증후군 계열)은 독시사이클린 노출 후 예방(doxy-PEP) 임상시험이 다수 연결되어 있습니다. 그러나 이는 성매개감염 예방 시험으로 질환 분류와의 정합성이 불확실하며, 이번 적응증을 뒷받침하는 근거는 아닙니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “총 20건의 허가증이 모두 유효하며, 그중 수출용 허가도 포함됩니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Doxycyclate Hyclate (doxycycline hyclate) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4dc319c1-b7ef-40e4-9e66-fb24cfdefea8) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 8건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

