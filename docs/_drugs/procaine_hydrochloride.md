---
layout: default
title: Procaine Hydrochloride
parent: 모델 예측만 (L5)
nav_order: 779
evidence_level: L5
indication_count: 10
drugbank_id: DB00721
monitor_inn: "Procaine"
predicted_indications: ["methemoglobinemia", "methemoglobinemia, alpha type", "Tourette syndrome", "anaphylaxis", "methemoglobin reductase deficiency", "hyperthyroidism", "fibromyalgia", "tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa"]
last_modified_at: 2026-12-19
description: "Procaine Hydrochloride: 예측 신규 적응증 메트헤모글로빈혈증 (methemoglobinemia) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Procaine Hydrochloride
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

## Procaine Hydrochloride: 메트헤모글로빈혈증 (methemoglobinemia)
{: .text-alpha }

## 한 문장 요약

Procaine Hydrochloride는 에스테르형 국소마취제 계열의 약물입니다.
TxGNN 모델은 **메트헤모글로빈혈증(methemoglobinemia)**에 효과가 있을 수 있다고 예측했지만, 제공된 문헌 5편은 모두 procaine이 이 질환의 **원인**이 될 수 있다는 내용(증례 보고 등)이며 치료 효과를 뒷받침하지 않습니다. 등록된 임상시험은 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600305/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198301192/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200713495/EE) |
| 예측 신규 적응증 | 메트헤모글로빈혈증 (methemoglobinemia) |
| TxGNN 예측 점수 | 0.9950 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 3건 / 전체 5건) |
| 허가증 수 | 5건 (국내 1건 · 유효 0건 / 수출용 4건 · 유효 3건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Procaine Hydrochloride의 작용 기전(비공식 번역): “나트륨 채널 알파 소단위 차단제”. 영어 원문: "Sodium channel alpha subunit blocker" ([ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841), CC BY-SA 3.0; 확인일 2026-12-19). 일반적으로 procaine은 나트륨 채널을 차단하는 국소마취제입니다.

메트헤모글로빈혈증과의 기전상 연결은 치료 방향이 아닙니다. 문헌에는 procaine 정맥 투여 후 메트헤모글로빈혈증이 발생한 사례(PMID 5529388)와 리도카인 사용 후 발생 사례(PMID 14246695)가 보고되어 있습니다. procaine은 파라아미노벤조산 등으로 대사되며, 방향족 아민 계열 국소마취제는 헤모글로빈을 산화시킬 수 있습니다.

따라서 높은 예측 점수는 치료 효과가 아니라 약물과 질환 사이의 부작용 연관성을 반영했을 가능성이 큽니다. 이는 위양성 재창출 신호이자 안전성 우려로 해석해야 합니다.

## 근거 수준 판정

이 질환을 직접 연구한 문헌이 있기는 하지만, 모두 유발(부작용) 보고이며 치료 근거가 아닙니다. 치료 목적의 임상시험이나 연구가 없으므로 근거 수준은 L5로 판정합니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [5529388](https://pubmed.ncbi.nlm.nih.gov/5529388/) | 1970 | 증례 보고 | Acta Physiol Latino Am | 정맥 투여 procaine에 의한 메트헤모글로빈혈증 (원인 보고) |
| [14246695](https://pubmed.ncbi.nlm.nih.gov/14246695/) | 1965 | 증례 보고 | Lancet | 리도카인 투여 후 메트헤모글로빈혈증 |
| [3691245](https://pubmed.ncbi.nlm.nih.gov/3691245/) | 1987 | 임상 연구 | Zhonghua Wai Ke Za Zhi | 정맥 procaine 마취가 메트헤모글로빈 수치에 미치는 영향 (초록 없음) |
| [6705717](https://pubmed.ncbi.nlm.nih.gov/6705717/) | 1984 | 리뷰 | Drugs | 국소마취제의 합리적 사용에 관한 개괄 |
| [5644303](https://pubmed.ncbi.nlm.nih.gov/5644303/) | 1968 | 약동학 연구 | Am J Obstet Gynecol | procaine과 파라아미노벤조산의 인간 태반 통과 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 198301192 | 유니몬연질캡슐(수출명 : UNIMONE Softcapsule)(수출용) | 암갈색의 내용물을 함유한 진녹색의 타원형 연질캡슐제 | (주)넥스팜코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/198301192/EE) | 유효 |
| 200600305 | 프로칸주(염산프로카인)(수출용) | 무색 투명한 액이 들어 있는 무색 투명한 앰플 | 천우신약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600305/EE) | 유효 |
| 200713495 | 멘프란연질캡슐(수출용) | 암갈색의 내용물을 함유한 적자색의 장방형 연질캡슐 | (주)동구바이오제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200713495/EE) | 유효 |

위 표는 허가 5건 중 3건입니다.

<!-- licenses:end -->

허가증은 총 5건이며, 이 중 단일 성분 제제는 3건입니다. 나머지 2건은 복합제(유니몬연질캡슐, 멘프란연질캡슐, 모두 수출용)이므로 단일 성분 약물의 허가 현황 설명에서 제외했습니다.

<!-- review:begin kr-lf-20261225-procaine_hydrochloride-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Procaine Hydrochloride의 자료에는 허가 5건이 있고, 그중 3건이 유효하며 2건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M040724]염산프로카인 | 1 |
| 주성분 (MFDS 원문) | [M204304]피리독신염산염\|[M223262]티아민질산염\|[M222991]레티놀팔미테이트\|[M050724]서양칠엽수종자엑스\|[M223240]토코페롤아세테이트\|[M070379]마늘정유\|[M040133]리보플라빈\|[M204268]프로카인염산염 | 1 |
| 주성분 (MFDS 원문) | [M204304]피리독신염산염\|[M223262]티아민질산염\|[M222991]레티놀팔미테이트\|[M050724]서양칠엽수종자엑스\|[M223240]토코페롤아세테이트\|[M040133]리보플라빈\|[M086537]마늘유\|[M204268]프로카인염산염 | 1 |
| 업체 | 천우신약(주) | 1 |
| 업체 | (주)넥스팜코리아 | 1 |
| 업체 | (주)동구바이오제약 | 1 |
| 제형 구성 | 복합제 | 2 |
| 제형 구성 | 단일제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 3건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-procaine_hydrochloride-1 -->

## 안전성 고려사항

- **핵심 우려**: procaine은 메트헤모글로빈 형성을 유도할 수 있다고 보고되어 있어, 메트헤모글로빈혈증 치료제로 사용하는 것은 부적절합니다. 메트헤모글로빈 환원효소 결핍 환자에서는 특히 위험할 수 있습니다.
- **과민반응**: 아나필락시스 및 호이녜(Hoigné) 증후군(procaine penicillin 주사 후 비알레르기성 색전-독성 반응)과 연관된 보고가 다수 있습니다. 에스테르형 국소마취제는 접촉성 피부염의 원인으로도 알려져 있습니다.

그 외 안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
메트헤모글로빈혈증에 대한 문헌은 procaine이 질환을 유발한다는 보고뿐이며 치료 근거가 없습니다. 예측은 위양성 가능성이 높고 안전성 우려가 있으므로 재창출 후보로 진행하지 않습니다.

**진행하려면 필요한 것:**
- 치료적 이점을 시사하는 직접적인 전임상·임상 근거 (현재 전무)
- 허가 문서에 기재된 경고·금기 사항 확인 및 정리
- 작용 기전(MOA) 데이터 확보 (예: DrugBank)

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200841 (procaine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200841) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 3건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

