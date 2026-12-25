---
layout: default
title: Cefoperazone
parent: 모델 예측만 (L5)
nav_order: 190
drugbank_id: DB01329
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-08
description: "Cefoperazone: 예측 신규 적응증 경화성 담관염 (Sclerosing Cholangitis) (근거 수준 L5). 기존 적응증: 세균 감염증 (허가 문서 본문이 확인되지 않아 항생제 계열 기준으로 기재)"
monitor_inn: "Cefoperazone"
predicted_indications: ["sclerosing cholangitis", "rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "gout", "meningococcal infection", "infectious otitis media", "IgG4-related sclerosing cholangitis"]
---

# Cefoperazone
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

## Cefoperazone: 세균 감염증에서 경화성 담관염으로
{: .text-alpha }

## 한 문장 요약

Cefoperazone은 3세대 세팔로스포린계 주사용 항생제로, 원래 세균 감염증 치료에 사용되어 왔습니다.
TxGNN 모델은 **경화성 담관염(Sclerosing Cholangitis)**에 효과가 있을 수 있다고 예측하지만, 현재 이 방향을 지지하는 **임상시험은 0건, 문헌도 0편**입니다.
모델 점수만 높을 뿐 실제 근거가 없어, 이 예측은 보류(Hold)를 권장합니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 세균 감염증 (허가 문서 본문이 확인되지 않아 항생제 계열 기준으로 기재) |
| 예측 신규 적응증 | 경화성 담관염 (Sclerosing Cholangitis) |
| TxGNN 예측 점수 | 0.9998 (전체 순위 743위) |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Cefoperazone의 작용 기전(비공식 번역): “세균 페니실린 결합 단백질 억제제”. 영어 원문: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL1200482 (cefoperazone sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200482), CC BY-SA 3.0; 확인일 2026-12-01). 알려진 정보에 따르면 Cefoperazone은 베타락탐계 항생제로, 세균 세포벽 합성을 억제하여 그람음성균(녹농균 포함)을 포함한 넓은 범위의 세균에 작용합니다. 설박탐과의 복합제로도 허가되어 있습니다.

경화성 담관염과 연결될 수 있는 점은 Cefoperazone이 담즙으로 상당량 배설된다는 것입니다. 또 항생제는 담관염 급성 악화 시 감염 관리에 쓰일 수 있습니다. 그러나 이는 질환 자체를 치료하는 효과가 아니라 합병 감염을 관리하는 것입니다. 이 배설 특성이 경화성 담관염의 경과를 개선한다는 근거도 제시된 자료에 없습니다. 따라서 기전상 타당성은 뒷받침되지 않습니다. 이 점수는 TxGNN 모델(딥러닝)에서 나온 것으로, 관련 질환 간에 모델이 학습한 유사성을 반영했을 수 있으며 생물학적 근거는 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 관련 문헌이 없습니다.

## 한국 시판 정보

허가 적응증 본문은 확인되지 않았고 허가 문서 링크만 확인되었습니다. 상당수가 수출용 허가입니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 199700538 | 페라탐주(설박탐나트륨ㆍ세포페라존나트륨)(수출명:오큐팔주,비센세프주) | 백색 또는 회백색 결정성 분말이 충진된 바이알제 | 국제약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199700538/EE) | 유효 |
| 199701650 | 세포라탐주사(설박탐나트륨.세포페라존나트륨) | 백색내지 회백색의 결정성 분말이 충진된 바이알 주사제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199701650/EE) | 유효 |
| 201600616 | 페라탐주2그램(설박탐나트륨·세포페라존나트륨) | 흰색 또는 회백색의 결정성 가루가 무색투명한 바이알에 든 쓸 때 녹여 쓰… | 국제약품(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201600616/EE) | 유효 |
| 200202759 | 세포페론주1그람(세포페라존나트륨)(수출용) | 백색 내지 황색을 띤 백색가루가 든 무색 투명한 바이알 | (주)유영제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200202759/EE) | 유효 |
| 200308852 | 세프졸락스주500밀리그람(세포페라존나트륨)(수출용)(수출명:CEFZOLAXInj.500mg,FORAZONEInj.500mg) | 백색내지황색을 띤 백색의 분말이 들어 있는 바이알제 | (주)테라젠이텍스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200308852/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-cefoperazone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Cefoperazone의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M020181]세포페라존나트륨 | 13 |
| 주성분 (MFDS 원문) | [M020181]세포페라존나트륨\|[M020307]설박탐나트륨 | 2 |
| 주성분 (MFDS 원문) | [M218546]설박탐나트륨·세포페라존나트륨\|[M020181]세포페라존나트륨\|[M020307]설박탐나트륨 | 1 |
| 주성분 (MFDS 원문) | [M218546]설박탐나트륨·세포페라존나트륨\|[M020181]세포페라존나트륨\|[M257132]설박탐나트륨 | 1 |
| 주성분 (MFDS 원문) | [M020307]설박탐나트륨\|[M020181]세포페라존나트륨 | 1 |
| 주성분 (MFDS 원문) | [M020307]설박탐나트륨\|[M020181]세포페라존나트륨\|[M255329]설박탐나트륨.세포페라존나트륨 | 1 |
| 업체 | 한국코러스(주) | 3 |
| 업체 | 화일약품(주) | 2 |
| 업체 | 천우신약(주) | 2 |
| 업체 | 국제약품(주) | 2 |
| 업체 | 대한약품공업(주) | 2 |
| 업체 | 그 밖에 8종 | 8 |
| 제형 구성 | 단일제 | 13 |
| 제형 구성 | 복합제 | 6 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-cefoperazone-1 -->

## 안전성 고려사항

**약물 상호작용**: 14건이 확인되었으며 모두 중등도(Moderate)입니다.
- **아미노글리코사이드계**: Kanamycin, Neomycin, Streptomycin, Amikacin(리포솜 제형 포함), Gentamicin
- **항응고제**: Warfarin, Heparin
- **기타**: Ethanol, Chloramphenicol, Ethinylestradiol, Mycophenolic acid, Pemetrexed, Picosulfuric acid

Ethanol과는 disulfiram 유사 반응 위험이 있고, 항응고제와는 응고 이상 위험이 있어 주의가 필요합니다.

경고 및 금기 사항은 허가사항을 참조하세요.

## 다른 예측 적응증 참고

TxGNN 상위 10개 예측 중 근거가 있는 항목은 대부분 이미 확립된 감염증 영역입니다. 진정한 의미의 재창출이라기보다 기존 사용의 연장입니다.

| 예측 적응증 | 근거 수준 | 평가 | 비고 |
|-----------|---------|------|------|
| 폐렴 | L1 | Proceed with Guardrails | 임상시험 2건, 문헌 20편. Cefoperazone-sulbactam vs cefepime 비열등성 RCT(2019) 등이 있으나 대체로 기존 사용에 가까움. 내성 양상, 항생제 적정 사용, DDI 주의 필요 |
| 기관지염 | L2 | Research Question | 1980년대 다기관 임상 연구 중심. 비세균성 가능성 고려 필요 |
| 수막구균 감염 | L5 | Research Question | 소규모 예비 보고 1건. CNS 투과성이 ceftriaxone/cefotaxime보다 낮음 |
| 감염성 중이염 | L4 | Research Question | 간접 근거만 있음 |
| 류마티스 관절염, 통풍, IgG4 관련 경화성 담관염 등 | L5 | Hold | 기전 근거 없음 |

## 결론 및 다음 단계

**결정: Hold**

**사유:**
1순위 예측인 경화성 담관염은 모델 점수(0.9998)만 높고 임상시험과 문헌이 전혀 없으며, 기전상 연결고리도 질환 치료와 무관한 담즙 배설 특성뿐입니다. 근거 수준이 L5이므로 현 단계에서는 개발을 진행하기 어렵습니다.

**진행하려면 필요한 것:**
- 경화성 담관염에서 Cefoperazone의 효과를 뒷받침하는 전임상 또는 임상 근거
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 허가사항(경고·금기)의 확인 및 안전성 검토
- 근거가 상대적으로 충분한 폐렴(감염증) 쪽을 우선 검토하는 방안(내성 양상 및 DDI 가드레일 전제)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200482 (cefoperazone sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200482) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

