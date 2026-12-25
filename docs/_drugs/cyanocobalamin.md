---
layout: default
title: Cyanocobalamin
parent: 모델 예측만 (L5)
nav_order: 238
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Cyanocobalamin: 예측 신규 적응증 비오틴 대사 질환 (Biotin Metabolic Disease) (근거 수준 L5). 기존 적응증: 임신·수유기, 발육기, 노년기의 비타민 D 보급, 뼈·이의 발육불량, 구루병의 예방 (마이칼큐정 허가 기준)"
monitor_inn: "CYANOCOBALAMIN"
predicted_indications: ["biotin metabolic disease"]
---

# Cyanocobalamin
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

## Cyanocobalamin: 비타민 B12 보충에서 비오틴 대사 질환으로
{: .text-alpha }

## 한 문장 요약

Cyanocobalamin(시아노코발라민)은 비타민 B12 제제로, 한국에서 비타민 보급과 안구 증상 완화 등의 용도로 허가되어 있습니다.
TxGNN 모델은 **비오틴 대사 질환(Biotin Metabolic Disease)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 뒷받침하는 **임상시험은 0건**이며 **문헌 1편**(생물공학적 비타민 생산에 관한 리뷰)만 확인됩니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 임신·수유기, 발육기, 노년기의 비타민 D 보급, 뼈·이의 발육불량, 구루병의 예방 (마이칼큐정 허가 기준) |
| 예측 신규 적응증 | 비오틴 대사 질환 (Biotin Metabolic Disease) |
| TxGNN 예측 점수 | 0.9960 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Cyanocobalamin 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “임상약리학 비타민 B12는 성장, 세포 증식, 조혈, 그리고 핵단백질 및 미엘린 합성에 필수적이다.” 영어 원문: "CLINICAL PHAMRACOLOGY Vitamin B12 is essential to growth, cell reproduction, hematopoiesis, and nucleoprotein and myelin synthesis." ([DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d), 버전 2025-12-08; 확인일 2026-11-19). 알려진 정보에 따르면 cyanocobalamin은 수용성 비타민 B12 제제로, 단일 성분 제제와 복합 영양 제제 형태로 널리 쓰이고 있습니다.

다만 B12 의존 효소(methylmalonyl-CoA mutase, methionine synthase)는 비오틴 의존 카르복실화 효소(propionyl-CoA carboxylase 등)와 프로피온산·원탄소 대사 경로에서 인접해 있습니다. 이 예측 점수는 TxGNN 모델(딥러닝)에서 나온 것이며, 모델이 관련 질환 간에 학습한 유사성을 반영했을 가능성이 있을 뿐 생물학적 근거는 아닙니다.

그러나 이 예측은 사실상 모델 점수에만 의존합니다. 비오틴 결핍증(biotinidase 결핍, holocarboxylase synthetase 결핍 등)의 표준 치료는 비오틴 보충이며, cyanocobalamin이 이러한 질환을 직접 치료한다는 기전적 근거는 없습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [1368195](https://pubmed.ncbi.nlm.nih.gov/1368195/) | 1992 | Review | Journal of Chemical Technology and Biotechnology | 비타민 및 보조효소의 생물공학적 생산 공정 개관. 비오틴 대사 질환에 대한 치료 효과를 직접 다루지는 않음 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 202300936 | 마이칼큐정 | 황갈색의 장방형 필름코팅정제 | 명문제약(주) | — | 유효 |
| 200811904 | 틴클점안액 | 무색 투명한 플라스틱 용기에 든 적색의 점안액 | 유니메드제약(주) | — | 유효 |
| 199803691 | 아이루비로즈점안액 | 적색의 투명한 용액 | 유니메드제약(주) | — | 유효 |
| 201803073 | 헤모닉스주(시아노코발라민) | 밝은 적색 내지 적색의 투명한 액이 든 갈색 유리 앰플 주사제 | 대한약품공업(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201803073/EE) | 유효 |
| 202503371 | 마이칼유정 | 적갈색의 장방형 필름코팅정제 | 명문제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/202503371/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-cyanocobalamin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cyanocobalamin의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M223289]폴산\|[M202210]DL-세린\|[M040805]건조황산제일철\|[M096429]시아노코발라민 | 2 |
| 주성분 (MFDS 원문) | [M096429]시아노코발라민 | 2 |
| 주성분 (MFDS 원문) | [M222998]L-리신염산염\|[M254960]시프로헵타딘오로트산염수화물\|[M096429]시아노코발라민\|[M246203]DL-카르니틴염산염 | 2 |
| 주성분 (MFDS 원문) | [M204304]피리독신염산염\|[M081378]오로트산카르니틴\|[M253171]아데닌염산염\|[M096429]시아노코발라민\|[M040133]리보플라빈\|[M081379]항독성간장엑스 | 2 |
| 주성분 (MFDS 원문) | [M204304]피리독신염산염\|[M096429]시아노코발라민\|[M096428]벤포티아민 | 2 |
| 주성분 (MFDS 원문) | [M223289]폴산\|[M247470]시트르산칼슘수화물\|[M233228]콜레칼시페롤농축물(분말형)\|[M096429]시아노코발라민 | 1 |
| 주성분 (MFDS 원문) | 그 밖에 9종 | 9 |
| 업체 | 대한약품공업(주) | 3 |
| 업체 | 명문제약(주) | 2 |
| 업체 | 유니메드제약(주) | 2 |
| 업체 | (주)셀트리온제약 | 2 |
| 업체 | 에이치케이이노엔(주) | 2 |
| 업체 | 그 밖에 9종 | 9 |
| 제형 구성 | 복합제 | 18 |
| 제형 구성 | 단일제 | 2 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cyanocobalamin-1 -->

## 안전성 고려사항

- **약물 상호작용**: 총 100건의 상호작용이 조회되었으며, 일부는 다음과 같습니다.
  - 경미(Minor): famotidine, ranitidine, cimetidine, nizatidine(H2 차단제), omeprazole, esomeprazole, lansoprazole, dexlansoprazole, rabeprazole, pantoprazole(양성자펌프억제제), potassium chloride
  - 등급 미상(Unknown): metformin, glimepiride, rosiglitazone, acarbose, mesalazine, doxycycline, morphine, sucralfate

  위산억제제 및 metformin 등은 비타민 B12 흡수에 영향을 줄 수 있으므로 병용 시 주의가 필요합니다. 그 밖의 경고·금기 사항은 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
이 예측은 TxGNN 점수(0.9960)에만 의존하며(근거 수준 L5), 지지하는 임상시험이 없고 문헌도 직접 관련성이 낮은 리뷰 1편뿐입니다. 비오틴 대사 질환의 표준 치료는 비오틴 보충이므로 cyanocobalamin의 치료적 타당성은 현재 확인되지 않습니다.

**진행하려면 필요한 것:**
- 작용 기전(MOA) 데이터 확보 및 B12-비오틴 대사 경로 연계에 대한 기전 분석
- 비오틴 대사 질환(biotinidase 결핍, holocarboxylase synthetase 결핍 등)에 대한 직접적인 전임상·임상 근거
- 허가사항(경고·금기) 확인: 현재 허가 문서 내용이 확보되지 않아 안전성 검토가 불가능함
- 허가 적응증 원문 확인: 다수 허가증의 적응증이 링크로만 제공되어 내용 확인이 필요함
- 투여 경로 적합성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

