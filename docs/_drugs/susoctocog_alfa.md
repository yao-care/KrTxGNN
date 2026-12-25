---
layout: default
title: Susoctocog Alfa
parent: 모델 예측만 (L5)
nav_order: 712
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "Susoctocog alfa"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "congenital factor XIII deficiency", "adenosine deaminase deficiency"]
description: "Susoctocog Alfa: 예측 신규 적응증 Primary release disorder of platelets (근거 수준 L5). 기존 적응증: 성인 후천성 혈우병 A 환자의 출혈 치료 이 약은 본 빌레브란트 환자의 치료에는 사용하지 않는다."
---

# Susoctocog Alfa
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

## Susoctocog Alfa: Primary release disorder of platelets
{: .text-alpha }

## 한 문장 요약

Susoctocog alfa는 B-도메인 결손 재조합 돼지 서열 혈액응고 VIII인자로, 원래 출혈 에피소드 치료(후천성 혈우병 A)에 사용되는 약입니다.
관련 임상시험은 **1건**(시판 후 조사), 문헌은 **20편**입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 성인 후천성 혈우병 A 환자의 출혈 치료 이 약은 본 빌레브란트 환자의 치료에는 사용하지 않는다. ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202300956/EE)) |
| 예측 신규 적응증 | Primary release disorder of platelets |
| TxGNN 예측 점수 | 0.9994 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 1건 / 전체 1건) |
| 허가증 수 | 1건 (유효 1건) |
| 권장 결정 | Proceed with Guardrails |

> 참고: 예측 순위 1~3위(혈소판 방출 장애, 가성 폰빌레브란트병, 글란츠만 혈소판무력증)는 TxGNN 점수가 더 높지만, 임상시험과 문헌이 전혀 없고 기전적 근거도 없어 보류(Hold) 대상입니다. 이 보고서는 근거가 존재하는 "혈우병"을 중심으로 평가했습니다.

## 이 예측이 타당한 이유는?

현재 상세한 작용 기전 데이터는 수집되지 않았습니다. 알려진 정보에 따르면 Susoctocog alfa는 결핍되었거나 중화된 FVIII 활성을 보충하는 재조합 돼지 서열 FVIII입니다. 돼지 서열이라 사람 항-FVIII 억제항체(inhibitor)와의 교차반응이 낮아, 억제항체가 있는 환자에서도 기능적 FVIII 활성을 제공할 수 있습니다.

이 점은 자가항체가 FVIII을 공격하는 후천성 혈우병 A에 직접 부합합니다. 선천성 혈우병 A 중 억제항체 보유 환자(CHAWI)에서도 이론적으로 적용 가능하며, 수술 환자 대상 3상 단일군 연구(PMID 38317504)와 체외 트롬빈 생성 보정 연구(PMID 35765670)가 이를 탐색했습니다. 다만 선천성 혈우병 A에 대해 확립된 허가 치료는 아니며, 제공된 근거는 대부분 후천성 형태에 관한 것입니다. 따라서 이 결과는 진정한 재창출 근거라기보다 허가 적응증에 대한 실사용·후향적 근거에 가깝습니다.

## 임상시험 근거

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT06461533](https://clinicaltrials.gov/study/NCT06461533) | N/A | 모집 중 | 25 | 일본에서 후천성 혈우병 A 출혈 치료 시 OBIZUR 전례 시판 후 조사. 이상반응과 유효성 확인 목적이며 관찰 연구로 대조 효능 근거는 없음 |

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [39158833](https://pubmed.ncbi.nlm.nih.gov/39158833/) | 2024 | 2/3상 공개 라벨 | Int J Hematol | 일본 후천성 혈우병 A 성인 중증 출혈에서 rpFVIII 안전성·효능 평가 (NCT04580407) |
| [38317504](https://pubmed.ncbi.nlm.nih.gov/38317504/) | 2024 | 3상 단일군 | Haemophilia | 수술을 받는 억제항체 보유 선천성 혈우병 A 환자에서 rpFVIII 평가 |
| [37584309](https://pubmed.ncbi.nlm.nih.gov/37584309/) | 2023 | 실사용 코호트 | Haemophilia | 후천성 혈우병 A 시판 후 비중재 안전성 연구 |
| [27098420](https://pubmed.ncbi.nlm.nih.gov/27098420/) | 2016 | Review | Drugs | 다국적 2/3상 시험(평가 가능 28명)에서 중증 출혈에 효과적이고 내약성 양호 |
| [32698943](https://pubmed.ncbi.nlm.nih.gov/32698943/) | 2020 | 코호트 | Blood Transfus | 이탈리아 고령 후천성 혈우병 A 9명의 실사용 경험 |
| [37510704](https://pubmed.ncbi.nlm.nih.gov/37510704/) | 2023 | 증례군/Review | J Clin Med | 후천성 혈우병에서 수술 및 예방 요법 |
| [40812597](https://pubmed.ncbi.nlm.nih.gov/40812597/) | 2025 | PK 연구 | J Thromb Haemost | 후천성 혈우병 A에서 정밀한 FVIII 조절을 위한 약동학 전략 |
| [35765670](https://pubmed.ncbi.nlm.nih.gov/35765670/) | 2022 | 체외 연구 | Res Pract Thromb Haemost | 억제항체 보유 선천성 혈우병 A 혈장에서 트롬빈 생성 보정 |
| [31448877](https://pubmed.ncbi.nlm.nih.gov/31448877/) | 2020 | 연구 | J Thromb Haemost | 후천성 혈우병 A에서 rpFVIII 교차반응 억제항체 (GTH-AH 01/2010) |
| [41436689](https://pubmed.ncbi.nlm.nih.gov/41436689/) | 2025 | Case report | CEN Case Rep | 후천성 혈우병 A 환자의 혈액투액 시작 시 susoctocog alfa와 emicizumab 병용 관리 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202300956 | 오비주르주[서스옥토코그알파(돼지혈액응고VIII인자,유전자재조합)] | 이 약은 흰색의 동결건조 분말이 무색 투명한 바이알에 든 주사제이고, 첨… | 한국다케다제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202300956/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-susoctocog_alfa-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Susoctocog Alfa의 자료에는 허가 1건이 있고, 그중 1건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M283628]서스옥토코그알파(돼지혈액응고VIII인자,유전자재조합) | 1 |
| 업체 | 한국다케다제약(주) | 1 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 1건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-susoctocog_alfa-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
"혈우병"과 "후천성 응고인자 결핍"에 대한 근거는 후천성 혈우병 A라는 기허가 적응증에 대한 실사용·후향 자료가 중심입니다. 무작위 대조시험은 없으며, 선천성 혈우병 A 확장은 별도 정당화가 필요합니다. 반면 혈소판 기능 장애 등 점수가 높은 다른 예측들은 기전과 근거가 없어 Hold가 적절합니다.

**진행하려면 필요한 것:**
- 허가사항 원문(경고·금기·적응증)의 확보와 분석
- 상세한 약물 작용 기전(MOA) 데이터 보완
- 억제항체 보유 선천성 혈우병 A에 대한 추가 임상 근거와 별도 적응증 정당화
- 시판 후 조사(NCT06461533) 결과 모니터링 및 FVIII 활성 모니터링 계획(단일 단계 응고법 기반)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 1건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

