---
layout: default
title: Streptokinase
parent: 모델 예측만 (L5)
nav_order: 703
evidence_level: L5
indication_count: 5
monitor_inn: "Streptokinase"
predicted_indications: ["Prinzmetal angina", "hemoglobinopathy", "peripheral vascular disease", "peripheral arterial disease", "partial deletion of the short arm of chromosome 16"]
last_modified_at: 2026-11-24
description: "Streptokinase: 예측 신규 적응증 프린츠메탈 협심증 (근거 수준 L5). 기존 적응증: 1. 급성심근경색 2. 급성기저정맥혈전증, 급성폐색전증, 급성동맥폐색증"
---

# Streptokinase
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **5** 건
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

## Streptokinase: 혈전용해제에서 프린츠메탈 협심증으로
{: .text-alpha }

## 한 문장 요약

Streptokinase는 플라스미노겐을 활성화해 혈전을 녹이는 혈전용해 약물로, 국내에는 수출용 주사제로 허가되어 있습니다. TxGNN 모델은 **프린츠메탈 협심증(Prinzmetal angina)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 다룬 근거는 **증례 보고 1건과 종설 1편**뿐이고 등록된 임상시험은 없습니다. 이 질환의 핵심 병리는 관상동맥 경련이어서 기전상 연결고리도 약합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 급성심근경색 2. 급성기저정맥혈전증, 급성폐색전증, 급성동맥폐색증 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199904106/EE)) |
| 예측 신규 적응증 | 프린츠메탈 협심증 |
| TxGNN 예측 점수 | 0.9980 |
| 근거 수준 | L5 (직접 관련 연구는 증례 보고 1건과 종설 1편) |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 7건 / 전체 14건) |
| 허가증 수 | 14건 (국내 1건 · 유효 0건 / 수출용 13건 · 유효 7건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Streptokinase의 작용 기전(비공식 번역): “플라스미노겐 활성화제”. 영어 원문: "Plasminogen activator" ([ChEMBL CHEMBL2108147 (streptokinase): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108147), CC BY-SA 3.0; 확인일 2026-11-19). 검토된 문헌에 따르면 streptokinase는 플라스미노겐을 플라스민으로 전환하고, 플라스민이 혈전의 피브린을 분해합니다. 그래서 심근경색, 말초동맥 폐색, 폐색전증 같은 혈전성 질환에 쓰여 왔습니다.

프린츠메탈 협심증과의 연결고리는 혈전입니다. 불안정 허혈 증후군에서 관상동맥 내 혈전이 관찰된 바 있고, 변이형 협심증 환자에게 심근경색이 생겨 streptokinase로 치료한 증례도 보고되었습니다. 다만 이 질환의 본질은 관상동맥 연축(vasospasm)이며, 표준 치료는 칼슘채널차단제와 질산염 같은 혈관확장제입니다. 혈전용해는 합병증인 심근경색에만 관련될 뿐 기저 질환에는 작용하지 않습니다. 높은 예측 점수는 이 약이 심근경색에 쓰여 온 이력을 반영한 것일 가능성이 큽니다.

## 문헌 근거

등록된 관련 임상시험은 없고, 문헌은 다음과 같습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [15457281](https://pubmed.ncbi.nlm.nih.gov/15457281/) | 2004 | 증례 보고 | Kardiologia Polska | 변이형 협심증 환자(49세 남성)에게 발생한 심근경색을 streptokinase, 칼슘길항제, 질산염으로 치료해 성공했고 3년간 증상 없이 안정적임 |
| [6335445](https://pubmed.ncbi.nlm.nih.gov/6335445/) | 1984 | 종설 | Giornale Italiano di Cardiologia | 관상동맥 연축은 임상·혈관조영·생리학적 근거가 있을 때만 진단해야 하며, 변이형 협심증과 동의어가 아님 |
| [7315724](https://pubmed.ncbi.nlm.nih.gov/7315724/) | 1981 | 코호트/관찰 연구 | American Heart Journal | 불안정 협심증 등 불안정 허혈 증후군 환자의 혈관조영에서 관상동맥 내 혈전 소견이 관찰됨 (변이형 협심증을 직접 다룬 연구는 아님) |
| [2535772](https://pubmed.ncbi.nlm.nih.gov/2535772/) | 1989 | 진단 연구 | American Journal of Cardiology | 급성 심근경색의 항미오신 항체 영상 진단 연구이며, 일부 환자가 streptokinase 혈전용해 치료를 받음 (이 약의 효과를 평가한 연구는 아님) |

<!-- review:begin kr-lt-20261225-streptokinase-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Streptokinase을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT04252963](https://clinicaltrials.gov/study/NCT04252963) | Clinical Trial to Assess the Efficacy and Safety of MUCOLASE Tablet(Streptokinase • Streptodornase) | Phase 4 | Unknown | 346 | Konkuk University Medical Center | 2018-11-02 – 2021-05 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-streptokinase-1 -->

## 한국 시판 정보

허가 적응증 문구는 텍스트가 아닌 MFDS 문서 링크로만 제공되어, 아래 표에서는 링크 형태로 표시합니다. 제품명에 모두 "수출용"이 붙어 있어 국내 시판 여부는 별도 확인이 필요합니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199904106 | 에스키나제주1,500,000IU(스트렙토키나제)(수출용) | 백색~담황색의 가루가 든 무색 투명한 바이알 주사제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199904106/EE) | 유효 |
| 199800042 | 프로키나제주사750,000IU(스트렙토키나제)(수출용) | 담황색의 가루가 든 바이알 | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199800042/EE) | 유효 |
| 199904108 | 에스키나제주250,000IU(스트렙토키나제)(수출용) | 백색~담황색의 가루가 든 무색 투명한 바이알 주사제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199904108/EE) | 유효 |
| 201502392 | 유유스트렙토키나제주1,500,000IU(수출용) | 흰색~담황색의 가루가 든 무색투명한 바이알 주사제 | (주)유유제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502392/EE) | 유효 |
| 199904107 | 에스키나제주750,000IU(스트렙토키나제)(수출용) | 백색~담황색의 가루가 든 무색 투명한 바이알 주사제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199904107/EE) | 유효 |

위 표는 허가 14건 중 5건입니다.

<!-- licenses:end -->

위 표는 전체 7건 중 5건이며, 나머지 2건은 한국코러스(주)의 에스나제주 150만단위와 75만단위입니다.

<!-- review:begin kr-lf-20261225-streptokinase-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Streptokinase의 자료에는 허가 14건이 있고, 그중 7건이 유효하며 7건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M050842]스트렙토키나제 | 7 |
| 업체 | 대한뉴팜(주) | 3 |
| 업체 | 한국코러스(주) | 2 |
| 업체 | 동국제약(주) | 1 |
| 업체 | (주)유유제약 | 1 |
| 제형 구성 | 단일제 | 7 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 7건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-streptokinase-1 -->

## 안전성 고려사항

**약물 상호작용**: 이 보고서용으로 수집한 데이터에서 총 100건의 상호작용이 확인되었으며, 그중 20건의 세부 정보가 있습니다.
- **주요(Major) 등급**: abciximab, acalabrutinib, apixaban, avapritinib, betrixaban, bivalirudin, deferasirox, ibritumomab tiuxetan, tositumomab(I-131). 대부분 항응고·항혈소판 계열이거나 출혈 위험을 높이는 약물입니다.
- **중등도(Moderate) 등급**: 아세틸살리실산(아스피린), ibuprofen, ketorolac, celecoxib, diclofenac(외용), aminocaproic acid, 오메가-3 지방산, 생강, fenfluramine, sibutramine.

경고 및 금기 정보는 수집되지 않았으므로 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
- 프린츠메탈 협심증의 핵심 병리인 관상동맥 연축에는 streptokinase가 작용하지 않고, 직접 근거도 증례 보고 1건 수준입니다.
- 혈전용해가 의미 있는 것은 심근경색 같은 혈전성 합병증에 한정되며, 이는 이 약의 기존 용도와 겹칩니다.
- 참고로 같은 약물의 다른 예측 질환인 말초동맥 폐색 관련 질환은 코크란 체계적 문헌고찰 등 더 많은 문헌이 있지만, 현재는 재조합 tPA와 우로키나제가 우선 사용됩니다.

**진행하려면 필요한 것:**
- MFDS 허가사항 원문(적응증, 경고, 금기)의 확보와 분석
- 상세 작용 기전(MOA) 데이터 확보
- 변이형 협심증에서 혈전용해제의 이득을 평가한 임상 근거(관찰 연구 이상)
- 수출용 허가 제품의 국내 실제 공급·시판 여부 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL2108147 (streptokinase): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108147) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 7건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

