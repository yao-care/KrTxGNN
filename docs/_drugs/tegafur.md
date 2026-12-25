---
layout: default
title: Tegafur
parent: 모델 예측만 (L5)
nav_order: 719
evidence_level: L5
indication_count: 8
monitor_inn: "Tegafur"
predicted_indications: ["cecum villous adenoma", "cecum neuroendocrine tumor G1", "lipoma of colon", "cecal disease", "colon leiomyoma", "benign neoplasm of cecum", "colonic lymphangioma", "cavernous hemangioma of colon"]
last_modified_at: 2026-11-25
description: "Tegafur: 예측 신규 적응증 Cecum villous adenoma (근거 수준 L5). 기존 적응증: 1. 위암 1) 진행성 및 전이성 또는 재발성 위암, 위암의 수술 후 보조화학요법 2) 도세탁셀 및…"
---

# Tegafur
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

## Tegafur: Cecum villous adenoma
{: .text-alpha }

## 한 문장 요약

Tegafur는 5-fluorouracil(5-FU)의 경구용 전구약물로, 한국에서는 다른 성분과의 복합제로 허가되어 있습니다. 다만 허가 적응증의 구체적인 문구는 이번에 정리된 데이터에 포함되어 있지 않습니다.
다만 이 예측은 기존 항암 용도와 같은 방향이어서 엄밀한 의미의 재창출이라기보다 기존 종양학적 사용의 연장선에 가깝습니다.

<!-- review:begin kr-lic-20261125-tegafur-1 -->

> **검토 정정 (2026-11-25)**: 원래 문장: “Tegafur는 5-fluorouracil(5-FU)의 경구용 전구약물로, 한국에서 단일 성분 제제로 허가되어 있습니다.” 식품의약품안전처 MFDS 품목허가 상세정보(ItemPermitDetail.xlsx, 2026-03)의 주성분명으로 허가 품목별 단일·복합 여부를 확인했습니다: 이 성분이 들어 있는 국내 허가 품목은 모두 다른 성분과의 복합제여서 「단일 성분 제제」라는 표기를 고쳤습니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261125-tegafur-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 위암 1) 진행성 및 전이성 또는 재발성 위암, 위암의 수술 후 보조화학요법 2) 도세탁셀 및 옥살리플라틴 과 병용하여 절제 가능한 국소 진행성 위암의 수술 전 보조요법 2. 두경부암 진행성 또는 재발성 두경부암 3. 췌장암 국소 진행성 또는 전이성 췌장암 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200300393/EE)) |
| 예측 신규 적응증 | Cecum villous adenoma |
| TxGNN 예측 점수 | 0.9986 |
| 근거 수준 | L5 (완료된 Phase 3 RCT 다수) |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 6건) |
| 허가증 수 | 6건 (유효 5건) |
| 권장 결정 | Proceed with Guardrails |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Tegafur의 작용 기전(비공식 번역): “RNA 억제제; 티미딜산 합성효소 억제제; DNA 억제제”. 영어 원문: "RNA inhibitor; Thymidylate synthase inhibitor; DNA inhibitor" ([ChEMBL CHEMBL20883 (tegafur): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL20883), CC BY-SA 3.0; 확인일 2026-11-19). 알려진 정보에 따르면 Tegafur는 간 CYP2A6에 의해 5-FU로 전환되는 경구 전구약물입니다. 활성 대사체는 티미딜산 합성효소를 억제하고 RNA/DNA에 삽입되어 세포독성을 나타냅니다.

UFT 제제에서는 uracil이 디하이드로피리미딘 탈수소효소(DPD)를 경쟁적으로 억제하여 5-FU 노출을 높입니다. 이는 대장암에서 확립된 플루오로피리미딘 기전이므로, 예측과의 기전적 연결은 직접적이며 높은 TxGNN 점수와도 부합합니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT00378716](https://clinicaltrials.gov/study/NCT00378716) | Phase 3 | 완료 | 1608 | II/III기 결장암에서 UFT+LV vs 5-FU+LV 비교 |
| [NCT00152230](https://clinicaltrials.gov/study/NCT00152230) | Phase 3 | 완료 | 900 | Dukes C 대장암 수술 후 UFT vs 수술 단독 |
| [NCT00392899](https://clinicaltrials.gov/study/NCT00392899) | Phase 3 | 완료 | 2025 | 근치 절제 II기 결장암에서 UFT vs 관찰 |
| [NCT00660894](https://clinicaltrials.gov/study/NCT00660894) | Phase 3 | 완료 | 1535 | III기 결장암 보조요법으로 UFT+LV vs TS-1 |
| [NCT00905047](https://clinicaltrials.gov/study/NCT00905047) | Phase 3 | 완료 | 89 | Xeloda vs UFT+폴린산, 환자 선호도 교차 비교 |
| [NCT03448549](https://clinicaltrials.gov/study/NCT03448549) | Phase 3 | 불명 | 1191 | III기 대장암 보조요법으로 SOX vs XELOX |
| [NCT00385970](https://clinicaltrials.gov/study/NCT00385970) | Phase 3 | 불명 | 380 | IIB/III기 대장암에서 UFT+PSK vs UFT+LV |
| [NCT00209742](https://clinicaltrials.gov/study/NCT00209742) | Phase 3 | 불명 | 340 | III기 대장암 수술 후 UFT+LV 계열 요법 비교 |
| [NCT00004860](https://clinicaltrials.gov/study/NCT00004860) | Phase 2 | 완료 | 정보 없음 | 75세 이상 전이성 대장암에서 UFT+LV |
| [NCT01225744](https://clinicaltrials.gov/study/NCT01225744) | Phase 2 | 완료 | 47 | 전이성 대장암 1차 치료에서 cetuximab+irinotecan+oxaliplatin+UFT |

그 밖에 Phase 2 이하 시험, 관찰 연구, 진행 예정 시험이 추가로 있습니다. 위 표는 가장 관련성 높은 10건만 나열했습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [31917122](https://pubmed.ncbi.nlm.nih.gov/31917122/) | 2020 | RCT | Clin Colorectal Cancer | 고위험 III기 결장암에서 SOX vs UFT/LV 보조요법 (ACTS-CC 02) |
| [33714860](https://pubmed.ncbi.nlm.nih.gov/33714860/) | 2021 | RCT | ESMO Open | ACTS-CC 02 5년 생존 추적: SOX는 DFS에서 UFT/LV보다 우월하지 않음 |
| [33950962](https://pubmed.ncbi.nlm.nih.gov/33950962/) | 2021 | 코호트 연구 및 메타분석 | Medicine | II/III기 결장암에서 UFT vs 5-FU 보조요법 비교 |
| [27056996](https://pubmed.ncbi.nlm.nih.gov/27056996/) | 2016 | RCT (Phase 3) | Ann Oncol | II/III기 직장암 보조요법으로 S-1 vs UFT (ACTS-RC) |
| [10089948](https://pubmed.ncbi.nlm.nih.gov/10089948/) | 1999 | 메타분석 | Jpn J Clin Oncol | 경구 플루오로피리미딘 보조요법 개별 환자 자료 메타분석 |
| [17952521](https://pubmed.ncbi.nlm.nih.gov/17952521/) | 2007 | Review | Surg Today | UFT 수술 후 보조화학요법의 임상 근거와 기전 |
| [16111469](https://pubmed.ncbi.nlm.nih.gov/16111469/) | 2005 | Review | Expert Rev Anticancer Ther | 결장암 병기별 항암화학요법 선택지 |
| [25209093](https://pubmed.ncbi.nlm.nih.gov/25209093/) | 2014 | 합의 가이드라인 | Clin Colorectal Cancer | 아시아 전이성 대장암 치료 합의안 |
| [36676634](https://pubmed.ncbi.nlm.nih.gov/36676634/) | 2022 | 코호트 연구 | Medicina | IIA기 결장암에서 UFT 보조요법의 이점 |
| [11320674](https://pubmed.ncbi.nlm.nih.gov/11320674/) | 2001 | 증례 보고 | Cancer Chemother Pharmacol | 전이성 결장암 환자의 UFT 유발 용혈성 빈혈 |

<!-- review:begin kr-lt-20261225-tegafur-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Tegafur을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT03006705](https://clinicaltrials.gov/study/NCT03006705) | Study of Adjuvant ONO-4538 With Resected Gastric Cancer | Phase 3 | Completed | 800 | Busan Clinical Site1 · Busan Clinical Site2 · Busan Clinical Site3 외 21곳 | 2017-01-31 – 2023-03-31 |
| [NCT06109779](https://clinicaltrials.gov/study/NCT06109779) | Rilvegostomig + Chemotherapy as Adjuvant Therapy for Biliary Tract Cancer After Resection (ARTEMIDE-Biliary01) | Phase 3 | Active Not Recruiting | 760 | Research Site | 2023-12-04 – 2030-05-03 |
| [NCT02746796](https://clinicaltrials.gov/study/NCT02746796) | Study of ONO-4538 in Gastric Cancer | Phase 2/3 | Completed | 680 | Gyeongnam Clinical Site · Busan Clinical Site · Daegu Clinical Site 1 외 20곳 | 2016-03 – 2022-11-17 |
| [NCT00985556](https://clinicaltrials.gov/study/NCT00985556) | Oxaliplatin and S-1 or Oxaliplatin and Capecitabine in Treating Patients With Recurrent, Metastatic, or Unresectable Gastric Cancer | Phase 2 | Unknown | 130 | Yonsei Cancer Center at Yonsei University Medical Center | 2009-01 |
| [NCT00994968](https://clinicaltrials.gov/study/NCT00994968) | Doxorubicin Hydrochloride, Cyclophosphamide, Docetaxel, and S-1 Before Surgery in Treating Women With Stage II or Stage III Breast Cancer | Phase 2 | Unknown | 49 | Yonsei Cancer Center at Yonsei University Medical Center | 2009-07 |
| [NCT00625937](https://clinicaltrials.gov/study/NCT00625937) | Docetaxel and S-1 Followed By Radiation Therapy and Low-Dose Cisplatin in Treating Patients With Stage III or Stage IV Head and Neck Cancer | Phase 2 | Unknown | 46 | Yonsei Cancer Center at Yonsei University Medical Center | 2006-11 |
| [NCT00659113](https://clinicaltrials.gov/study/NCT00659113) | S-1, Cisplatin, and Radiation Therapy in Treating Patients With Stage IIA, Stage III, or Stage IVA Esophageal Cancer That Can Be Removed by Surgery | Phase 2 | Unknown | 32 | Yonsei Cancer Center at Yonsei University Medical Center | 2008-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 7건이 확인되었고 그중 7건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-tegafur-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200300393 | 티에스원캡슐20,25 | 티에스원 캡슐 20 : 백색의 분말 및 입자를 함유한 백색의 불투명한 경… | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200300393/EE) | 유효 |
| 201706903 | 테고캡슐25 | 흰색의 가루 및 입자를 함유한 상부 주황색, 하부 흰색의 불투명한 경질… | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706903/EE) | 유효 |
| 199700694 | 유에프티캡슐 | 본품은 백색의 가루가 든 백색 상의 및 하의의 경질캅셀제이다. | 제일약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199700694/EE) | 유효 |
| 201706904 | 테고캡슐20 | 흰색의 가루 및 입자를 함유한 흰색의 불투명한 경질 캡슐제 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201706904/EE) | 유효 |
| 200612254 | 타그린캡슐[수출용](수출명: Tagcil Capsule) | 상부 청색,하부 백색의 경질캡슐제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200612254/EE) | 유효 |

위 표는 허가 6건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 기존 세포독성 약물 (플루오로피리미딘 계열, 5-FU 전구약물) |
| 골수억제 위험 | 중등도로 추정 (플루오로피리미딘 계열의 일반적 특성) |
| 구토 유발성 등급 | 저~중등도 |
| 모니터링 항목 | CBC(분류 포함), 간·신기능 |
| 취급 방호 | 세포독성 약물 취급 규정 준수 필요 |

이 약물에 대한 구체적 독성 데이터는 이번에 정리된 자료에 없으므로, 허가사항의 경고 및 주의사항을 참조하세요.

<!-- review:begin kr-lf-20261225-tegafur-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Tegafur의 자료에는 허가 6건이 있고, 그중 5건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M250314]오테라실칼륨\|[M051785]테가푸르\|[M250313]기메라실 | 3 |
| 주성분 (MFDS 원문) | [M071967]우라실\|[M051785]테가푸르 | 2 |
| 업체 | 제일약품(주) | 2 |
| 업체 | 명문제약(주) | 2 |
| 업체 | 대한뉴팜(주) | 1 |
| 제형 구성 | 복합제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-tegafur-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

참고로 문헌에는 UFT 투여 중 용혈성 빈혈 증례(PMID 11320674)와 S-1 투여 후 고중성지방혈증 증례(PMID 32936722)가 보고되어 있습니다.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
UFT 기반 요법의 대규모 완료 Phase 3 RCT가 여러 건 있어 결장·대장암 보조요법에서 근거가 강합니다. 그러나 허가 적응증 본문, 안전성 정보, 작용 기전 데이터가 확인되지 않아 조건부로 진행하는 것이 적절합니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(첨부문서) PDF를 내려받아 허가 적응증, 경고, 금기 확인
- DrugBank 등에서 작용 기전(MOA) 데이터 보완
- 시판 현황(취소 여부) 확인
- 일부 시험(상태 불명)의 최신 진행 상태 및 결과 확인
- DPD 결핍 등 약물유전체 및 약물 상호작용 모니터링 계획 수립

**참고: 기타 예측 질환**
순위 2~10위 예측(맹장 융모선종, 맹장 신경내분비종양 G1, 대장 지방종, 맹장 질환, 대장 평활근종, 맹장 양성 신생물, 직장 S상 결장 접합부 신생물, 대장 림프관종, 대장 해면상 혈관종)은 직접 연구 근거가 없거나 대장암 사례 보고 수준입니다. 대부분 양성 병변으로 세포독성 화학요법의 근거가 없어 모두 보류(Hold) 대상입니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL20883 (tegafur): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL20883) |
| 2026-11-25 | 단일·복합 표기: “Tegafur는 5-fluorouracil(5-FU)의 경구용 전구약물로…” → 허가 품목의 주성분명 기준으로 복합제임을 명시 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 7건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

