---
layout: default
title: Gefitinib
parent: 모델 예측만 (L5)
nav_order: 371
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Gefitinib: 예측 신규 적응증 치은 섬유종증 (Fibromatosis, gingival) (근거 수준 L5). 기존 적응증: EGFR TK 활성 변이가 있는 국소 진행성 또는 전이성 비소세포폐암의 치료"
monitor_inn: "GEFITINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "lung benign neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "lung germ cell tumor", "pulmonary sulcus neoplasm", "junctional epidermolysis bullosa"]
---

# Gefitinib
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **9** 건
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

## Gefitinib: 비소세포폐암에서 치은 섬유종증으로
{: .text-alpha }

## 한 문장 요약

Gefitinib은 EGFR 티로신 키나제 억제제로, 한국에서 EGFR 변이 양성 비소세포폐암 치료에 사용되는 약물입니다. TxGNN 모델은 **치은 섬유종증(Fibromatosis, gingival)**에 효과가 있을 수 있다고 예측하지만, 이를 뒷받침하는 **임상시험과 문헌은 현재 0건**입니다. 모델 예측만 있는 단계입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | EGFR TK 활성 변이가 있는 국소 진행성 또는 전이성 비소세포폐암의 치료 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502377/EE)) |
| 예측 신규 적응증 | 치은 섬유종증 (Fibromatosis, gingival) |
| TxGNN 예측 점수 | 0.9989 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 6건) |
| 허가증 수 | 6건 (유효 6건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터가 이 보고서에 수록되어 있지 않습니다. 다만 수집된 문헌에 따르면 gefitinib은 EGFR 티로신 키나제를 선택적으로 억제하여 세포 증식, 생존, 혈관신생에 관여하는 신호전달을 차단하는 약물입니다.

치은 섬유종증(유전성 치은 섬유종증)과 EGFR 억제 사이에 확립된 기전적 연관성은 확인되지 않았습니다. 이번 예측 점수는 TxGNN 모델(딥러닝)에서 나온 것으로, 관련 질환 사이에서 모델이 학습한 유사성을 반영할 수 있으며 생물학적 근거는 아닙니다. 임상시험이나 문헌의 뒷받침도 없습니다.

참고로 예측 순위 상위의 폐 관련 질환(폐 섬유종, 폐 과오종 등)은 gefitinib의 폐암 적응증과 관련된 질환 사이에서 TxGNN 모델(딥러닝)이 학습한 유사성을 반영했을 가능성이 높으며, 생물학적 근거는 아닙니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201502377 | 스펙사정250밀리그램(게피티니브) | 갈색의 원형 필름코팅정 | 일동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502377/EE) | 유효 |
| 201503147 | 제피티닙정250밀리그램(게피티니브) | 갈색의 원형 필름코팅정제 | 한미약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503147/EE) | 유효 |
| 201502268 | 이레피논정(게피티니브) | 갈색의 원형 필름코팅정 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201502268/EE) | 유효 |
| 201503506 | 이레티닙정250밀리그램(게피티니브) | 갈색의 원형 필름코팅정 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503506/EE) | 유효 |
| 200307971 | 이레사정(게피티니브) | 갈색의 원형 필름코팅정 | 한국아스트라제네카(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200307971/EE) | 유효 |

위 표는 허가 6건 중 5건입니다.

<!-- licenses:end -->

## 세포독성

| 항목 | 내용 |
|------|------|
| 세포독성 분류 | 표적치료제 (EGFR 티로신 키나제 억제제) |
| 골수억제 위험 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 구토 유발성 등급 | 허가사항의 경고 및 주의사항을 참조하세요 |
| 모니터링 항목 | 허가사항의 경고 및 주의사항을 참조하세요. 문헌상 간질성 폐질환, 피부독성, QT 연장 관련 보고가 있어 호흡기·피부·심전도·간기능 관찰이 고려됩니다. |
| 취급 방호 | 허가사항의 경고 및 주의사항을 참조하세요 |

<!-- review:begin kr-lf-20261225-gefitinib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Gefitinib의 자료에는 허가 6건이 있고, 그중 6건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M099313]게피티니브 | 6 |
| 업체 | 일동제약(주) | 1 |
| 업체 | 한미약품(주) | 1 |
| 업체 | 신풍제약(주) | 1 |
| 업체 | (주)종근당 | 1 |
| 업체 | 한국아스트라제네카(주) | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-gefitinib-1 -->

## 안전성 고려사항

- **금기 관련 지식 그래프 신호**: 간 질환, 담낭 질환, 간질성 폐질환, 폐 섬유증, 염증 후 폐 섬유증이 약물-질환 금기 관계로 연결되어 있습니다. 이는 허가사항 문구가 아닌 지식 그래프 기반 정보입니다.
- **약물 상호작용**: 총 100건이 조회되었으며, 주요 항목은 다음과 같습니다.
  - 위산 억제제(중등도): famotidine, ranitidine, cimetidine, nizatidine, omeprazole, esomeprazole, lansoprazole, dexlansoprazole, pantoprazole, rabeprazole
  - CYP 관련 가능성이 있는 약물(중등도): clarithromycin, aprepitant, dexamethasone, miconazole, clotrimazole, naltrexone, troglitazone
  - 등급 미상: calcitriol, glimepiride
- **신규 적응증 관련 우려**: 피부독성이 흔한 약물이므로, 피부 기저막 질환 등 피부 취약 질환에서는 특히 주의가 필요합니다.

그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
치은 섬유종증에 대해서는 TxGNN 점수(0.9989)만 있고 임상시험과 문헌이 전혀 없으며, EGFR 억제와의 기전적 연관성도 확립되지 않았습니다. 근거 수준은 L5로, 현재로서는 개발을 진행할 근거가 부족합니다.

**진행하려면 필요한 것:**
- EGFR 신호전달과 치은 섬유종증 병태생리의 연관성에 대한 기전 연구 및 전임상 근거
- 허가사항(경고·금기·적응증)의 확보 및 분석
- 작용 기전(MOA) 데이터 보완
- 폐 섬유증·간질성 폐질환 등 지식 그래프상 금기 신호의 검토
- 폐암 관련 예측 질환(폐구 신생물)은 기존 비소세포폐암 적응증과의 중복 여부 및 EGFR 변이 상태 기준을 별도로 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

