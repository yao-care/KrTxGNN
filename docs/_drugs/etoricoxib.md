---
layout: default
title: Etoricoxib
parent: 모델 예측만 (L5)
nav_order: 330
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-01
description: "Etoricoxib: 예측 신규 적응증 편두통 (Migraine Disorder) (근거 수준 L5). 기존 적응증: 골관절염(퇴행관절염)의 증상이나 징후의 완화"
monitor_inn: "Etoricoxib"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "atrophoderma vermiculata", "ulerythema ophryogenesis", "pulmonary hypertension", "benign prostatic hyperplasia (disease)", "kyphoscoliotic heart disease", "headache disorder", "trigeminal autonomic cephalalgia"]
---

# Etoricoxib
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

## Etoricoxib: 근골격계 통증·염증에서 편두통으로
{: .text-alpha }

## 한 문장 요약

Etoricoxib은 선택적 COX-2 억제제로, 원래 류마티스 관절염, 골관절염, 강직성 척추염, 급성 통증, 통풍 등의 치료에 사용되는 약물입니다.
TxGNN 모델은 **편두통(Migraine Disorder)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 직접 뒷받침하는 **임상시험은 0건**이고 간접적인 **문헌 1편**만 있어 근거가 매우 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 골관절염(퇴행관절염)의 증상이나 징후의 완화 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102595/EE)) |
| 예측 신규 적응증 | 편두통 (Migraine Disorder) |
| TxGNN 예측 점수 | 0.9990 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 6건 / 전체 12건) |
| 허가증 수 | 12건 (유효 6건) |
| 권장 결정 | Hold (연구 질문 단계) |

<!-- review:begin kr-lic-20261201x-etoricoxib-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “기존 적응증 / 류마티스 관절염, 골관절염, 만성 요통, 강직성 척추염, 급성 통증, 통풍 (약리학 자료 기준)” 원래 칸은 약리학 자료 기준의 해외 적응증 목록이었습니다. 식품의약품안전처 허가사항(효능·효과)을 확인할 수 있는 국내 에토리콕시브 품목은 모두 「골관절염(퇴행관절염)의 증상이나 징후의 완화」입니다. 류마티스 관절염, 강직성 척추염, 급성 통증, 통풍 등은 국내 허가 효능·효과에 없습니다. 근거: [식품의약품안전처 의약품안전나라 허가사항(효능·효과) PDF, 품목 202102595](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102595/EE); [식품의약품안전처 의약품안전나라 허가사항(효능·효과) PDF, 품목 201406032](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201406032/EE).

<!-- review:end kr-lic-20261201x-etoricoxib-1 -->

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Etoricoxib의 작용 기전(비공식 번역): “사이클로옥시게나제-2 억제제”. 영어 원문: "Cyclooxygenase-2 inhibitor" ([ChEMBL CHEMBL416146 (etoricoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416146), CC BY-SA 3.0; 확인일 2026-11-19). 다만 약리학 자료에 따르면 Etoricoxib은 COX-2(PTGS2)를 표적으로 하는 선택적 억제제입니다. COX-2 억제는 프로스타글란딘 E2(PGE2) 합성을 줄여 염증과 통증을 완화합니다.

편두통은 프로스타글란딘 및 신경인성 염증과 관련된 통증 질환이어서, COX-2 억제가 기전상 적용될 가능성이 있습니다. 다만 현재 제공된 문헌은 Etoricoxib의 편두통 효능을 직접 다룬 연구가 아니므로, 이 연관성은 가설 수준입니다.

참고로 이 약물의 다른 예측 질환 중 **두통 질환(Headache Disorder)**과 **삼차신경 자율신경성 두통(Trigeminal Autonomic Cephalalgia)**에서는 증례 보고 수준의 근거가 확인되었습니다. 원발성 찌르는 두통, 인도메타신 반응성 두통, 이차성 기침 두통에서 Etoricoxib 반응이 보고되었으며, 이는 프로스타글란딘 매개 기전과 부합합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

편두통 관련 예측 질환(편두통, 및 편두통 감수성)에서 확인된 문헌입니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [29209105](https://pubmed.ncbi.nlm.nih.gov/29209105/) | 2017 | 전임상 (동물/체외) | Mediators of Inflammation | 쥐 삼차신경절에서 Etoricoxib 등 NSAID가 CGRP 및 PGE2 방출에 미치는 영향 평가. 편두통에서 COX 억제의 기전을 간접적으로 뒷받침 |
| [42841395](https://pubmed.ncbi.nlm.nih.gov/42841395/) | 2026 | 리뷰 | Pain Management | 라마단 금식 유발 두통에 대한 범위 문헌고찰. Etoricoxib 효능 연구가 아니며 간접적 근거 |

**관련 두통 질환 문헌 (참고)**

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [35277974](https://pubmed.ncbi.nlm.nih.gov/35277974/) | 2022 | 증례 시리즈 | Headache | Etoricoxib과 celecoxib이 인도메타신 반응성 두통에서 대안이 될 수 있음 |
| [36893522](https://pubmed.ncbi.nlm.nih.gov/36893522/) | 2023 | 증례 보고 | Clin Neurol Neurosurg | 이차성 기침 두통 2례에서 Etoricoxib 반응 확인 |
| [17883876](https://pubmed.ncbi.nlm.nih.gov/17883876/) | 2007 | 증례 보고 | J Med Case Reports | 특발성 찌르는 두통에 Etoricoxib 사용 |
| [18171381](https://pubmed.ncbi.nlm.nih.gov/18171381/) | 2008 | 증례 보고 | Eur J Neurol | 원발성 찌르는 두통이 Etoricoxib에 반응할 수 있음 |
| [25229174](https://pubmed.ncbi.nlm.nih.gov/25229174/) | 2014 | 증례 보고 (이상반응) | Clin Neuropharmacol | Etoricoxib에 의해 유발되었을 가능성이 있는 가역적 뇌혈관 수축 증후군 (안전성 신호) |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202102606 | 보령에토리콕시브정30밀리그램(에토리콕시브) | 청녹색 사과 모양의 양면이 볼록한 필름코팅정 | (주)보령 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102606/EE) | 유효기간만료 |
| 202102595 | 알리콕시브정30밀리그램(에토리콕시브) | 청녹색 사과 모양의 양면이 볼록한 필름코팅정 | 알리코제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102595/EE) | 유효 |
| 202103410 | 테라콕시브정30밀리그램(에토리콕시브) | 청녹색 사과 모양의 양면이 볼록한 필름코팅정 | (주)테라젠이텍스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202103410/EE) | 유효 |
| 202103411 | 다나콕스정30밀리그램(에토리콕시브) | 청록색 원형의 양면이 볼록한 필름코팅정 | 아주약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202103411/EE) | 유효 |
| 201406032 | 알콕시아정30밀리그램(에토리콕시브) | 한면에는 101, 다른면에는 ACX30이라고 새겨진 청녹색 사과 모양의… | 한국오가논(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201406032/EE) | 유효 |

위 표는 허가 12건 중 5건입니다.

<!-- licenses:end -->

위 표 외에도 단일제 허가가 더 있습니다(유효·취소 건수는 빠른 개요 참조). 허가 적응증 본문은 이번 데이터에 포함되어 있지 않아, 식약처 의약품안전나라의 허가사항 문서를 확인해야 합니다.

<!-- review:begin kr-lic-20261124b-etoricoxib-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “위 5건 외에 6건의 단일제 허가가 더 있습니다.” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-etoricoxib-1 -->

<!-- review:begin kr-lf-20261225-etoricoxib-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Etoricoxib의 자료에는 허가 12건이 있고, 그중 6건이 유효하며 6건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M260064]에토리콕시브 | 6 |
| 업체 | 알리코제약(주) | 1 |
| 업체 | (주)테라젠이텍스 | 1 |
| 업체 | 아주약품(주) | 1 |
| 업체 | 한국유니온제약(주) | 1 |
| 업체 | 하나제약(주) | 1 |
| 업체 | 그 밖에 1종 | 1 |
| 제형 구성 | 단일제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 6건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-etoricoxib-1 -->

## 안전성 고려사항

- **약물 상호작용**: 약리학 자료에서 COX-2(PTGS2)가 표적으로 확인되었으며, 구체적인 약물 간 상호작용 항목은 확인되지 않았습니다.
- **관련 안전성 신호 (문헌)**:
  - 텔미사르탄 및 저나트륨 식이 배경에서 Etoricoxib 투여 후 생명을 위협하는 고칼륨혈증과 급성 신기능 장애가 보고되었습니다 (PMID 21373319).
  - Etoricoxib 관련 가역적 뇌혈관 수축 증후군 가능성이 보고되었습니다 (PMID 25229174).
  - COX-2 억제제 계열은 심혈관 및 신장 위험(체액 저류, 고혈압 등)과 연관되어 있습니다.

주요 경고 및 금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold (연구 질문 단계)**

**사유:**
편두통 예측은 TxGNN 점수(0.9990)가 높지만, 직접적인 임상시험이 없고 문헌도 간접적이거나 전임상 수준입니다. 허가사항의 경고·금기 정보도 확보되지 않아 안전성 검토를 진행할 수 없습니다.

**진행하려면 필요한 것:**
- 식약처 허가사항(경고, 금기, 적응증) 확인 및 분석
- 상세한 작용 기전(MOA) 데이터 확보 (DrugBank 조회)
- 편두통에서 Etoricoxib의 효능을 직접 평가한 임상시험 또는 관찰 연구 검색
- 두통 질환 영역의 증례 보고 근거를 바탕으로 한 탐색적 연구 설계 검토
- 심혈관, 신장, 뇌혈관 위험에 대한 안전성 모니터링 계획 수립

**참고:** 예측 순위 2위(뇌간 조짐 편두통), 4~5위(위축성 피부 질환), 7위(전립선비대증), 8위(후만측만성 심장질환)는 임상 근거가 없는 모델 예측뿐이며, 6위(폐고혈압)는 안전성 신호가 있어 권고되지 않습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL416146 (etoricoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416146) |
| 2026-11-24 | 허가 건수: “위 5건 외에 6건의 단일제 허가가 더 있습니다.” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | 기존 적응증: 해외 적응증 목록 → 국내 허가 효능·효과(골관절염) | 정정 | [식품의약품안전처 의약품안전나라 허가사항(효능·효과) PDF, 품목 202102595](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102595/EE); [식품의약품안전처 의약품안전나라 허가사항(효능·효과) PDF, 품목 201406032](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201406032/EE) |
| 2026-12-01 | description 기존 적응증: 국내 허가 효능·효과로 정정 | 정정 | [식품의약품안전처 의약품안전나라 허가사항(효능·효과) PDF, 품목 202102595](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202102595/EE) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 6건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

