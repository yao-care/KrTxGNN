---
layout: default
title: Propylthiouracil
parent: 중등도 근거 (L3-L4)
nav_order: 635
evidence_level: L4
indication_count: 2
last_modified_at: 2026-11-24
description: "Propylthiouracil: 예측 신규 적응증 갑상선호르몬 수용체 β 변이에 의한 갑상선호르몬 저항성 (Resistance to thyroid hormone due to… (근거 수준 L4). 기존 적응증: 항갑상선제(갑상선 기능 항진 관련). 허가 적응증 원문은 이번 자료에 수록되지 않아 허가사항 문서 확인이 필요합니다"
monitor_inn: "PROPYLTHIOURACIL"
predicted_indications: ["resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "hyperthyroxinemia"]
---

# Propylthiouracil
{: .fs-9 }

근거 수준: **L4** | 예측 적응증: **2** 건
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

## 프로필티오우라실(Propylthiouracil): 갑상선 질환 치료제에서 갑상선호르몬 수용체 β 변이에 의한 갑상선호르몬 저항성으로
{: .text-alpha }

## 한 문장 요약

프로필티오우라실(PTU)은 갑상선호르몬 합성을 억제하는 항갑상선제로, 국내에서 단일제로 허가되어 시판 중입니다.
TxGNN 모델은 **갑상선호르몬 수용체 β 변이에 의한 갑상선호르몬 저항성(RTH-β)**에 효과가 있을 수 있다고 예측했습니다. 그러나 이를 직접 뒷받침하는 **임상시험은 0건**이고, 문헌 4편은 모두 질환 자체를 기술한 동물 모델 연구나 증례 보고입니다.
따라서 이 예측은 현재 모델 예측에 가까운 단계이며, 임상 적용 근거로는 부족합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 항갑상선제(갑상선 기능 항진 관련). 허가 적응증 원문은 이번 자료에 수록되지 않아 허가사항 문서 확인이 필요합니다. |
| 예측 신규 적응증 | 갑상선호르몬 수용체 β 변이에 의한 갑상선호르몬 저항성 (Resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta) |
| TxGNN 예측 점수 | 0.9966 |
| 근거 수준 | L4 (동물 모델·증례 수준의 간접 근거) |
| 한국 시판 현황 | 시판 중 (유효 허가 3건 / 전체 4건) |
| 허가증 수 | 4건 (유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Propylthiouracil 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “프로필티오우라실은 갑상선 호르몬의 합성을 억제하므로 갑상선기능항진증 치료에 효과적이다. 이 약물은 갑상선에 저장되어 있거나 혈중에 순환하고 있는 기존의 티록신 및 트리요오드티로닌을 불활성화하지 않으며, 경구 또는 주사로 투여된 갑상선 호르몬의 효과를 방해하지도 않는다.” 영어 원문: "Propylthiouracil inhibits the synthesis of thyroid hormones and thus is effective in the treatment of hyperthyroidism. The drug does not inactivate existing thyroxine and triiodothyronine that are stored in the thyroid or circulating in the blood, nor does it interfere with the effectiveness of thyroid hormones given by mouth or by injection." ([DailyMed: propylthiouracil prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d819e532-09ac-434a-84a6-636c4204c7aa), 버전 2026-08-27; 확인일 2026-11-19). 알려진 정보에 따르면 PTU는 갑상선 과산화효소(thyroid peroxidase)를 억제해 갑상선호르몬 합성을 줄이고, 말초에서 T4가 T3로 전환되는 것도 억제합니다.

RTH-β는 THRB 유전자 변이로 조직이 호르몬에 잘 반응하지 못하는 질환입니다. 이를 보상하려고 TSH가 높아지면서 T4와 T3 수치가 상승합니다. 호르몬 생성을 줄이는 PTU는 기전상 생각해 볼 수 있습니다. 하지만 이 접근은 일반적으로 **부적절한 것으로 간주됩니다**. TSH를 더 올려 갑상선종을 악화시킬 수 있고, 이미 저항성이 있는 조직에 갑상선기능저하를 유발할 수 있기 때문입니다.

검색된 문헌도 이런 우려를 뒷받침합니다. 한 증례에서는 갑상선중독증으로 오인해 PTU를 9개월 투여한 뒤 갑상선종이 오히려 커졌습니다. TxGNN의 높은 점수는 갑상선 축 관련 유전자 간 네트워크 근접성을 반영한 것일 가능성이 높고, 임상적 이득을 의미한다고 보기 어렵습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [22919057](https://pubmed.ncbi.nlm.nih.gov/22919057/) | 2012 | 동물 모델 연구 | Endocrinology | THRB 변이 마우스에서 TSH가 비대칭적 갑상선암 발생에 미치는 역할 규명 |
| [21909131](https://pubmed.ncbi.nlm.nih.gov/21909131/) | 2012 | 동물 모델 연구 | Oncogene | 우성 음성 TRβ 변이 마우스의 여포성 갑상선암에서 갑상선호르몬에 의한 종양세포 증식 활성화 |
| [12201835](https://pubmed.ncbi.nlm.nih.gov/12201835/) | 2002 | 증례/가족 연구 | Clinical Endocrinology | TRβ(M313T) 변이 가족에서 신생아 갑상선중독증과 산모 불임 보고 |
| [10724359](https://pubmed.ncbi.nlm.nih.gov/10724359/) | 1999 | 증례 보고 | Endocrine Journal | 태국 여성의 새로 발생한 TRβ(L330S) 변이. 갑상선중독증으로 오인해 PTU를 9개월 투여했으나 갑상선종이 커짐 |

이 문헌들은 질환과 TRβ 변이를 기술한 것이며, PTU가 확립된 치료제임을 보여주는 근거는 아닙니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200403919 | 프라실정(프로필치오우라실)(수출용) | 백색의 원형정제 | 대한뉴팜(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200403919/EE) | 유효 |
| 197800305 | 안티로이드정(프로필티오우라실) | 흰색의 정제 | 부광약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197800305/EE) | 유효 |
| 201800174 | 티우라실정(프로필티오우라실)(수출용) | 흰색의 원형 정제 | (주)바스칸바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201800174/EE) | 유효 |

위 표는 허가 4건 중 3건입니다.

<!-- licenses:end -->

국내 유통 제품은 사실상 안티로이드정입니다.

<!-- review:begin kr-lic-20261105-propylthiouracil-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “3건 모두 유효한 단일제 허가이며, 이 중 2건은 수출용입니다. 국내 유통 제품은 사실상 안티로이드정입니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 현재 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-propylthiouracil-1 -->

<!-- review:begin kr-lf-20261225-propylthiouracil-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Propylthiouracil의 자료에는 허가 4건이 있고, 그중 3건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223317]프로필티오우라실 | 2 |
| 주성분 (MFDS 원문) | [M040734]프로필치오우라실 | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 부광약품(주) | 1 |
| 업체 | (주)바스칸바이오제약 | 1 |
| 제형 구성 | 단일제 | 3 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-propylthiouracil-1 -->

## 안전성 고려사항

- **금기 관련 질환 (지식그래프 기반, 허가사항 원문 아님)**
  - 혈액 이상: 무과립구증, 호중구감소증, 백혈구감소증, 범혈구감소증, 혈소판감소증 및 선천성 호중구감소증 계열 질환
  - 갑상선 이상: 갑상선기능저하증, 점액부종, 선천성 갑상선기능저하증
  - 간·폐 이상: 약인성 간손상, 고빌리루빈혈증(길버트 증후군 포함), 간질성 폐질환
- **약물 상호작용**: 조회된 상호작용은 총 83건입니다. 주요 항목은 다음과 같습니다.
  - 중대(Major): 데페리프론(Deferiprone)
  - 중등도(Moderate): 날트렉손, 요오드화 I-131, 요오드화 I-123, 마시모렐린, 와파린, 디쿠마롤, 테오필린, 아미노필린, 옥스트리필린

정확한 경고 및 금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
RTH-β에 대한 PTU 근거는 동물 모델과 증례 수준이며 임상시험이 없습니다. 오히려 TSH 상승, 갑상선종 악화, 조직 갑상선기능저하 가능성 때문에 일반적으로 부적절한 접근으로 여겨집니다. TxGNN 점수가 높아도 임상적 타당성을 보장하지 않습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기) 확인: 현재 안전성 스크리닝을 진행할 수 없는 상태입니다.
- 상세한 약물 작용 기전(MOA) 데이터 보강
- RTH-β 환자에서 PTU의 이득과 위험을 평가한 임상 자료 (현재 없음)
- 참고로, 같은 약물의 다른 예측 적응증인 **신생아 갑상선중독증**은 임신 중 산모의 그레이브스병 치료를 통해 간접적으로 지지되는 근거가 있습니다(L3, 종설·가이드라인·코호트). 다만 기존 적응증과 상당 부분 겹치고 PTU의 간독성 위험이 있어, 이 방향은 별도로 검토할 가치가 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-24 | 삭제: “3건 모두 유효한 단일제 허가이며, 이 중 2건은 수출용입니다” | 정정 (2026-11-24 수정, 이전 판은 기록에 보존) | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: propylthiouracil prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d819e532-09ac-434a-84a6-636c4204c7aa) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

