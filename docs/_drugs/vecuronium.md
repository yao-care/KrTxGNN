---
layout: default
title: Vecuronium
parent: 모델 예측만 (L5)
nav_order: 781
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Vecuronium: 예측 신규 적응증 불면증 (Insomnia) (근거 수준 L5). 기존 적응증: 마취 시 근이완 (신경근 차단제)"
monitor_inn: "Vecuronium"
predicted_indications: ["insomnia (disease)", "irritable bowel syndrome"]
---

# Vecuronium
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **2** 건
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

## Vecuronium: 근이완(신경근 차단)에서 불면증으로
{: .text-alpha }

## 한 문장 요약

Vecuronium은 비탈분극성 신경근 차단제로, 전신마취 시 기관 삽관과 수술 중 근이완을 위해 사용되는 약입니다.
TxGNN 모델은 **불면증(Insomnia)**에 효과가 있을 수 있다고 예측하지만, 직접 뒷받침하는 근거는 **임상시험 1건(약동학 일반 연구)**뿐이며 문헌은 없습니다. 이 예측은 네트워크상의 연관성에서 나온 결과로 보이며 실질적인 근거는 매우 약합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 마취 시 근이완 (신경근 차단제) |
| 예측 신규 적응증 | 불면증 (Insomnia) |
| TxGNN 예측 점수 | 0.9934 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 5건 / 전체 5건) |
| 허가증 수 | 5건 (유효 5건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 확보되지 않았습니다. 일반적으로 알려진 정보에 따르면 Vecuronium은 신경근 접합부의 니코틴성 아세틸콜린 수용체에 작용하는 비탈분극성 신경근 차단제입니다. 진정이나 수면 유도 작용이 없고, 수면 조절과 관련된 중추 기전도 알려져 있지 않습니다.

따라서 기존 적응증(근이완)과 불면증 사이에는 기전상 뚜렷한 연관성이 없습니다. 높은 예측 점수는 마취 관련 약물들과 함께 등장하는 네트워크상의 동시 출현 패턴에서 비롯된 것으로 해석됩니다. 오히려 진정 없이 근이완제만 투여하면 마비 상태에서 의식이 있는 상황(마취 중 각성)이 생길 수 있어 환자에게 해로울 수 있습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | 완료 | 3,520 | 표준 치료로 투여된 소아 대상 연구 부족 약물의 약동학 연구. 불면증에 대한 Vecuronium의 효능 평가는 없음 (관련성 낮음) |

<!-- review:begin kr-lt-20261225-vecuronium-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Vecuronium을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01690364](https://clinicaltrials.gov/study/NCT01690364) | Comparison of the Effects of Vecuronium and Cisatracurium on Electrophysiologic Monitoring During Neurosurgery | N/A | Completed | 74 | Samsung Medical Center | 2012-07 – 2013-03 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 1건이 확인되었고 그중 1건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-vecuronium-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198900195 | 베카론주(베쿠로늄브롬화물) | [바이알] 투명색 바이알에 충진된 흰색 분말 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198900195/EE) | 유효 |
| 201403443 | 베크론주사4밀리그램(베쿠로늄브롬화물)(수출용) | 흰색의 결정성 가루 또는 덩어리가 든 무색 투명한 바이알 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403443/EE) | 유효 |
| 199100162 | 베카론주10밀리그램(베쿠로늄브롬화물) | 흰색 동결건조 분말이 들어있는 무색투명한 바이알 주사제 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199100162/EE) | 유효 |
| 201206851 | 베로늄주10mg(브롬화베쿠로니움)(수출용) | 백색의 결정성 가루 또는 덩어리가 무색 투명한 바이알에 든 쓸 때 녹여… | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201206851/EE) | 유효 |
| 201403444 | 베크론주사10밀리그램(베쿠로늄브롬화물)(수출용) | 흰색의 결정성 가루 또는 덩어리가 든 무색 투명한 바이알 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201403444/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-vecuronium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Vecuronium의 자료에는 허가 5건이 있고, 그중 5건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M254872]베쿠로늄브롬화물 | 4 |
| 주성분 (MFDS 원문) | [M082018]브롬화베쿠로니움 | 1 |
| 업체 | 이연제약(주) | 2 |
| 업체 | 명문제약(주) | 2 |
| 업체 | 대한뉴팜(주) | 1 |
| 제형 구성 | 단일제 | 5 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 5건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-vecuronium-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 85건이 확인되었습니다. 주요 항목은 다음과 같습니다.
  - **Major**: Paromomycin, Kanamycin, Neomycin (아미노글리코사이드계, 신경근 차단 증강 가능)
  - **Moderate**: Magnesium sulfate, Magnesium chloride, Vancomycin, Doxycycline, Tetracycline, Minocycline, Amphotericin B, Hydrocortisone, Dexamethasone, Prednisone, Metoclopramide, Mannitol 등
  - **Minor**: Ranitidine

경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
불면증 예측은 모델 점수만 있을 뿐 효능을 뒷받침하는 임상시험이나 문헌이 없습니다. 약물의 기전상 진정·수면 작용이 없고 오히려 위험할 수 있어, 현 단계에서 재창출을 진행할 근거가 없습니다.

**진행하려면 필요한 것:**
- 불면증과 연결되는 기전적 가설 및 전임상 근거
- 상세한 약물 작용 기전(MOA) 데이터
- 허가사항(경고·금기)의 확인 및 안전성 검토
- 상위 예측(과민성 대장 증후군, 신경순환 무력증 등)과 마찬가지로 임상·문헌 근거가 없으므로, 필요하다면 다른 예측 적응증을 포함해 재평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 5건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 1건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

