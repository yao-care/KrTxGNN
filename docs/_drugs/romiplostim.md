---
layout: default
title: Romiplostim
parent: 모델 예측만 (L5)
nav_order: 666
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Romiplostim: 예측 신규 적응증 혈소판 방출 장애 (primary release disorder of platelets) (근거 수준 L5). 기존 적응증: 1. 코르티코스테로이드 또는 면역글로불린 또는 비장절제술에 충분한 반응을 보이지 않은 만성 면역성(특발성)…"
monitor_inn: "ROMIPLOSTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "platelet-type bleeding disorder", "autosomal dominant macrothrombocytopenia", "Ehlers-Danlos syndrome, fibronectinemic type"]
---

# Romiplostim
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

## Romiplostim: 면역혈소판감소증에서 혈소판 방출 장애로
{: .text-alpha }

## 한 문장 요약

Romiplostim은 트롬보포이에틴(TPO) 수용체 작용제로, 만성 면역혈소판감소증(ITP) 치료에 사용되는 약물입니다.
TxGNN 모델은 **혈소판 방출 장애(primary release disorder of platelets)**에 효과가 있을 수 있다고 예측하지만, 이를 직접 뒷받침하는 임상시험은 **0건**이고 관련 문헌도 **1편**(ITP 기초 연구)에 그칩니다.
따라서 현재는 모델 예측 수준의 근거만 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 코르티코스테로이드 또는 면역글로불린 또는 비장절제술에 충분한 반응을 보이지 않은 만성 면역성(특발성) 혈소판 감소성 자반증 환자에서의 저혈소판증 치료. 이 약은 출혈의 위험이 증가하는 임상적 상태의 저혈소판증을 갖는 환자에서만 사용한다. 혈소판 수를 정상화시키기 위한 목적으로… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201103637/EE)) |
| 예측 신규 적응증 | 혈소판 방출 장애 (primary release disorder of platelets) |
| TxGNN 예측 점수 | 1.0000 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Romiplostim 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “Nplate는 내인성 TPO와 유사한 기전인 TPO 수용체에의 결합 및 활성화를 통해 혈소판 생성을 증가시킨다.” 영어 원문: "Nplate increases platelet production through binding and activation of the TPO receptor, a mechanism analogous to endogenous TPO." ([DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037), 버전 2026-06-23; 확인일 2026-11-19). 다만 약리 자료에 따르면 Romiplostim은 TPO 수용체(c-Mpl)에 작용하는 펩타이드 작용제로, 거핵구의 증식을 자극해 혈소판 생성을 늘립니다. ITP에서는 자가항체로 인한 혈소판 파괴와 생성 억제가 문제이므로, 혈소판 생성을 촉진하는 방식이 효과를 냅니다.

반면 혈소판 방출 장애는 혈소판 수는 대체로 정상이고 분비 기능이 손상된 질환입니다. 혈소판 수를 늘려도 근본적인 분비 결함이 교정될 가능성은 낮아, 기전상 연결고리가 약합니다. 확인된 문헌 1편(PMID 25682608)도 승인된 적응증인 ITP에서 자가항체가 전혈소판 형성을 억제한다는 내용이어서, 이 예측을 직접 뒷받침하지 않습니다. TxGNN 점수는 매우 높지만 직접적인 임상 근거는 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [25682608](https://pubmed.ncbi.nlm.nih.gov/25682608/) | 2015 | 기초/기전 연구 | Haematologica | ITP 환자의 항혈소판 자가항체가 거핵구의 전혈소판 형성을 억제하고 혈소판 생성을 저해함 (ITP 대상이며 방출 장애 직접 근거 아님) |

<!-- review:begin kr-lt-20261225-romiplostim-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Romiplostim을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT02773290](https://clinicaltrials.gov/study/NCT02773290) | Study of Romiplostim(AMG531) in Subjects With Aplastic Anemia | Phase 2/3 | Completed | 46 | Seoul | 2016-05 – 2020-07-28 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-romiplostim-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201103637 | 로미플레이트주250마이크로그램(로미플로스팀) | 무색투명한 유리바이알에 든 백색의 분말성 고체이며, 용해하면 무색 투명한… | 디케이에스에이치코리아(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201103637/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-romiplostim-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Romiplostim의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M252297]로미플로스팀 | 1 |
| 업체 | 디케이에스에이치코리아(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-romiplostim-1 -->

## 안전성 고려사항

- **약물 상호작용**: Carfilzomib과 병용 시 **Major** 등급 상호작용이 보고되어 있습니다.

그 밖의 안전성 정보는 허가사항을 참조하세요. 한편 TxGNN 후보 중 가성 폰빌레브란트병에 대해서는 혈전 위험이 고려사항으로 언급됩니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
TxGNN 점수는 매우 높지만 임상시험과 직접 근거 문헌이 없고, 혈소판 기능 결함 질환에서는 혈소판 수 증가가 기전상 도움이 되기 어렵습니다. 근거 수준은 L5입니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기, 적응증)의 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 혈소판 방출 장애에서 혈소판 수 증가의 임상적 이점을 뒷받침하는 전임상 또는 임상 근거
- 참고: 같은 약물의 다른 예측 후보 중 신생아 동종면역 혈소판감소증(FNAIT)은 L4 수준이며 후속 연구 질문 대상입니다. 구성성 혈소판감소증에 의한 출혈성 질환도 기전상 상대적으로 타당하므로, 우선순위 재검토 시 함께 고려할 수 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

