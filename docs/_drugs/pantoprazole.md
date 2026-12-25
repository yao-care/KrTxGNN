---
layout: default
title: Pantoprazole
parent: 모델 예측만 (L5)
nav_order: 578
evidence_level: L5
indication_count: 1
monitor_inn: "pantoprazole"
predicted_indications: ["duodenal obstruction"]
last_modified_at: 2026-11-24
description: "Pantoprazole: 예측 신규 적응증 십이지장 폐색 (duodenal obstruction) (근거 수준 L5). 기존 적응증: - 비미란성 위식도 역류질환의 치료 - 역류성 식도염의 재발방지를 위한 장기유지요법"
---

# Pantoprazole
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

## Pantoprazole: 양성자 펌프 억제제 → 십이지장 폐색 (duodenal obstruction)
{: .text-alpha }

## 한 문장 요약

Pantoprazole은 위산 분비를 억제하는 양성자 펌프 억제제 계열의 약물입니다.
TxGNN 모델은 **십이지장 폐색(duodenal obstruction)**에 효과가 있을 수 있다고 예측하지만, 이 질환을 직접 연구한 임상시험이나 문헌은 없어 근거 수준은 **L5**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | - 비미란성 위식도 역류질환의 치료 - 역류성 식도염의 재발방지를 위한 장기유지요법 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201208632/EE)) |
| 예측 신규 적응증 | 십이지장 폐색 (duodenal obstruction) |
| TxGNN 예측 점수 | 0.9921 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Pantoprazole 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “판토프라졸은 위벽세포의 분비 표면에 있는 (H +, K + )-ATPase 효소계에 공유 결합하여 위산 생성의 최종 단계를 억제하는 PPI이다. 이 작용으로 자극의 종류와 관계없이 기저 위산 분비와 자극된 위산 분비가 모두 억제된다.” 영어 원문: "Pantoprazole is a PPI that suppresses the final step in gastric acid production by covalently binding to the (H +, K + )-ATPase enzyme system at the secretory surface of the gastric parietal cell. This effect leads to inhibition of both basal and stimulated gastric acid secretion irrespective of the stimulus." ([DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b), 버전 2026-11-06; 확인일 2026-11-19). 일반적으로 pantoprazole은 위산 분비를 줄이는 약물로 알려져 있으나, 이번 자료에서는 이를 뒷받침하는 기전 정보가 확인되지 않았습니다.

십이지장 폐색은 협착, 종괴, 외부 압박 등 기계적 원인이 대부분입니다. 위산 억제는 동반된 궤양성 질환이나 증상을 완화할 수는 있어도 폐색 자체를 치료하기는 어렵습니다. 따라서 명확한 기전적 연결고리는 확인되지 않습니다. 높은 예측 점수는 치료적 근거보다는 십이지장 궤양 등 인접 질환과의 연관성을 반영한 것으로 보입니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [35305006](https://pubmed.ncbi.nlm.nih.gov/35305006/) | 2022 | 증례 보고 | Acta Gastro-Enterologica Belgica | 근위부 소장 폐색의 예상치 못한 원인을 다룬 증례. 정맥 pantoprazole 투여에도 증상이 지속되었으며, pantoprazole의 효능을 보여주는 근거는 아님 |

관련 임상시험 등록은 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201208632 | 레토프라정10밀리그램(에스-판토프라졸나트륨삼수화물) | 분홍색의 장용성 제피를 한 양면이 볼록한 타원형 정제 | 안국약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201208632/EE) | 유효 |
| 201205628 | 레토프라정20밀리그램(에스-판토프라졸나트륨 삼수화물) | 노란색의 장용성 제피를 한 양면이 볼록한 타원형 정제 | 안국약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201205628/EE) | 유효 |

위 표는 허가 최소 20건 중 2건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-pantoprazole-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Pantoprazole의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M089465]판토프라졸나트륨세스키히드레이트 | 18 |
| 주성분 (MFDS 원문) | [M254776]에스-판토프라졸나트륨삼수화물 | 2 |
| 업체 | 한림제약(주) | 3 |
| 업체 | 안국약품(주) | 2 |
| 업체 | 동아에스티(주) | 2 |
| 업체 | 영진약품(주) | 2 |
| 업체 | 알보젠코리아(주) | 2 |
| 업체 | 그 밖에 7종 | 9 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-pantoprazole-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 597건의 상호작용이 조회되었습니다. 주요(Major) 등급 예시는 다음과 같습니다.
  - Acalabrutinib
  - Atazanavir

  그 외 중등도(Moderate) 등급으로 hydrochlorothiazide, atorvastatin, fenofibrate, amphotericin B, amikacin, bosutinib, bumetanide 등이 있으며, cyanocobalamin, acetylsalicylic acid 등은 경미(Minor) 등급입니다.

허가사항의 경고 및 금기 정보는 허가 문서를 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
십이지장 폐색에 대해 pantoprazole의 효능을 직접 연구한 임상시험이나 문헌이 없고, 기계적 폐색에 산 억제제가 작용할 기전적 근거도 불분명합니다. 높은 예측 점수만으로 진행하기에는 근거가 부족합니다.

**진행하려면 필요한 것:**
- 약물 작용 기전(MOA) 데이터 확보
- 허가사항(경고, 금기, 적응증)의 확인
- 십이지장 폐색 또는 관련 증상에서 pantoprazole의 효과를 직접 평가한 연구
- 병용 약물(특히 Major 등급 상호작용)에 대한 안전성 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

