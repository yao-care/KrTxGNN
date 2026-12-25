---
layout: default
title: Nabumetone
parent: 모델 예측만 (L5)
nav_order: 533
evidence_level: L5
indication_count: 9
monitor_inn: "Nabumetone"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "WHIM syndrome", "rheumatoid nodulosis"]
last_modified_at: 2026-11-24
description: "Nabumetone: 예측 신규 적응증 말단중간형 이형성증, Hunter-Thompson형 (근거 수준 L5). 기존 적응증: 다음 증상 및 질환의 소염·진통 : 골관절염(퇴행관절염), 류마티스 관절염"
---

# Nabumetone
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

## Nabumetone: 허가 적응증 확인 불가에서 말단중간이형성증 헌터-톰슨형으로
{: .text-alpha }

## 한 문장 요약

Nabumetone은 한국에서 단일성분 제제로 허가된 비스테로이드성 소염진통제(NSAID)입니다. 다만 이번 데이터에는 허가 적응증의 본문 텍스트가 없고 링크만 있어, 구체적인 기존 적응증은 확인하지 못했습니다. TxGNN 모델은 **말단중간형 이형성증, Hunter-Thompson형(acromesomelic dysplasia, Hunter-Thompson type)**에 효과가 있을 수 있다고 예측합니다. 그러나 이를 뒷받침하는 **임상시험과 문헌은 0건**이며, 근거 수준은 L5(모델 예측만 있음)입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 다음 증상 및 질환의 소염·진통 : 골관절염(퇴행관절염), 류마티스 관절염 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201908446/EE)) |
| 예측 신규 적응증 | 말단중간형 이형성증, Hunter-Thompson형 |
| TxGNN 예측 점수 | 0.9999 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Nabumetone의 작용 기전(비공식 번역): “사이클로옥시게나제-2 억제제”. 영어 원문: "Cyclooxygenase-2 inhibitor" ([ChEMBL CHEMBL1070 (nabumetone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1070), CC BY-SA 3.0; 확인일 2026-11-19). 일반적으로 nabumetone은 NSAID이며, 활성 대사체 6-MNA가 COX를 억제하고 COX-2에 상대적으로 선택성을 보이는 것으로 알려져 있습니다. 다만 이 내용은 이번에 수집된 데이터가 아닌 일반 약리 지식입니다.

예측된 질환은 CDMP1/GDF5 기능 소실 변이로 생기는 희귀 골격 이형성증입니다. 연골과 뼈의 패턴 형성 이상이 원인입니다. Nabumetone이 GDF5/BMP 신호 경로에 작용한다는 근거는 없습니다. 따라서 0.9999라는 높은 점수는 TxGNN 모델(딥러닝)이 산출한 값이며, 모델이 학습한 관련 질환 간 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다. 생물학적·임상적 데이터의 뒷받침도 없습니다. 기대할 수 있는 것은 관절통에 대한 증상 완화 정도이며, 질환 자체를 개선하는 효과는 아닙니다.

## 한국 시판 정보

허가 적응증은 문서 링크로만 제공되어 본문을 확인할 수 없습니다. 아래는 목록 중 일부이며, 전체 목록이 아닐 수 있습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201908446 | 나부민정(나부메톤)(수출명: NABUMIN Tab.)(수출용) | 1. 주황색의 장방형 필름코팅정 2. 흰색의 장방형 필름코팅정 | (주)넥스팜코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201908446/EE) | 유효 |
| 200404646 | 나메톤정(나부메톤) | 황색의 장방형 필름코팅정제 | 주식회사제뉴원사이언스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200404646/EE) | 유효 |
| 199200885 | 한독렐라펜정(나부메톤) | 카라멜향을 가진 암적색의 장방형 제피정. | (주)한독 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199200885/EE) | 유효 |
| 200403776 | 코러스나부메톤정(수출명:TamenbunTablet, KORUME TAB.) | 내수용 : 황색의 타원형필름코팅정제 수출용 1 : 주황색의 타원형 필름코… | 한국코러스(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200403776/EE) | 유효 |
| 200411208 | 이텍스나부메톤정500mg | [내수용]황색의 타원형 필름코팅정제 | (주)테라젠이텍스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200411208/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-nabumetone-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Nabumetone의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M084590]나부메톤 | 20 |
| 업체 | (주)넥스팜코리아 | 1 |
| 업체 | 주식회사제뉴원사이언스 | 1 |
| 업체 | (주)한독 | 1 |
| 업체 | 한국코러스(주) | 1 |
| 업체 | 대한뉴팜(주) | 1 |
| 업체 | 그 밖에 15종 | 15 |
| 제형 구성 | 단일제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-nabumetone-1 -->

## 안전성 고려사항

허가사항의 경고·금기 정보는 이번 데이터에 포함되어 있지 않습니다. 자세한 내용은 허가사항을 참조하세요.

**약물 상호작용** (DDInter 기준, 총 100건 중 일부):
- **중등도**: hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide(전신 코르티코스테로이드 계열), acetylsalicylic acid, metformin, glimepiride, chlorpropamide, mesalazine, balsalazide, vancomycin 등
- **경미**: ranitidine, cimetidine, linaclotide

## 결론 및 다음 단계

**결정: Hold**

**사유:**
예측 점수는 매우 높지만, 직접 연구한 임상시험이나 문헌이 없고 기전적 연결도 확인되지 않습니다. 이 질환은 유전적 골격 발달 이상이어서 COX 억제로 근본 병태를 교정하기 어렵습니다. 같은 후보 목록에서는 류마티스 결절증(rheumatoid nodulosis)이 기전상 가장 개연성이 높지만, 이 역시 직접 근거가 없습니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증) 본문 확보
- 작용 기전 데이터 확보 (DrugBank 등)
- 예측 질환에 대한 전임상 또는 임상 근거 탐색
- 증상 완화 목적의 사용 가능성을 별도로 검토

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-11-20 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL1070 (nabumetone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1070) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

