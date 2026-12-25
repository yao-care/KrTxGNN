---
layout: default
title: Abacavir Sulfate
parent: 모델 예측만 (L5)
nav_order: 11
evidence_level: L5
indication_count: 3
drugbank_id: DB01048
monitor_inn: "Abacavir"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-12-01
description: "Abacavir Sulfate: 예측 신규 적응증 고양이 후천성 면역결핍 증후군 (feline acquired immunodeficiency syndrome) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Abacavir Sulfate
{: .fs-9 }

근거 수준: **L5** | 예측 적응증: **3** 건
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

## Abacavir Sulfate: 고양이 후천성 면역결핍 증후군 (feline acquired immunodeficiency syndrome)
{: .text-alpha }

## 한 문장 요약

Abacavir sulfate는 뉴클레오시드 역전사효소 억제제(NRTI) 계열의 항레트로바이러스제입니다.
TxGNN 모델은 **고양이 후천성 면역결핍 증후군(feline acquired immunodeficiency syndrome)**에 효과가 있을 수 있다고 예측합니다.
이를 지지하는 근거는 **체외 연구 문헌 1편**뿐이고 임상시험은 없습니다. 그 문헌도 3제 병용요법을 평가한 것이어서 이 약 단독의 효과는 확인할 수 없습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003860/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201104756/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503689/EE) |
| 예측 신규 적응증 | 고양이 후천성 면역결핍 증후군 (feline acquired immunodeficiency syndrome) |
| TxGNN 예측 점수 | 0.9979 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 3건) |
| 허가증 수 | 3건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

Abacavir는 세포 내에서 carbovir triphosphate로 전환된 뒤 바이러스 DNA 사슬 신장을 종결시키는 NRTI입니다. 위 기전은 NRTI 계열의 일반적인 약리 지식에 따른 설명입니다. ChEMBL(EMBL-EBI)에 등록된 Abacavir Sulfate의 작용 기전(비공식 번역): “제1형 인간 면역결핍 바이러스 역전사효소 억제제”. 영어 원문: "Human immunodeficiency virus type 1 reverse transcriptase inhibitor" ([ChEMBL CHEMBL4303288 (abacavir sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4303288), CC BY-SA 3.0; 확인일 2026-12-01).

고양이 면역결핍 바이러스(FIV)는 렌티바이러스로, 증식에 역전사효소를 사용합니다. 따라서 역전사효소를 표적으로 하는 abacavir가 작용할 수 있다는 기전상의 개연성은 있습니다. FIV 감염은 사람 HIV 감염의 동물 모델로도 활용되며, HIV에 활성이 있는 여러 역전사효소 억제제가 FIV에도 활성을 보인다고 알려져 있습니다.

다만 근거는 간접적입니다. 지지 문헌은 2002년의 체외 연구 1편이며, zidovudine, lamivudine, abacavir를 병용한 결과여서 abacavir 단독의 기여도를 분리할 수 없습니다. TxGNN 점수 0.9979는 컴퓨터 기반 예측값일 뿐이며 임상적 근거가 아닙니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [11684314](https://pubmed.ncbi.nlm.nih.gov/11684314/) | 2002 | 동물 모델 관련 병용요법 연구 (체외, 제목 기준 분류) | Antiviral Research | zidovudine, lamivudine, abacavir 병용 항레트로바이러스 요법이 체외에서 FIV 복제를 억제하는 효과를 평가했습니다. |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201003860 | 지아겐정300밀리그램(아바카비르황산염) | 노랑색의 양면이 볼록한 타원형 필름코팅 정제 | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003860/EE) | 유효 |
| 201104756 | 키벡사정 | 주황색의 장방형 필름코팅정제 | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201104756/EE) | 취하 |
| 201503689 | 트리멕정 | 보라색의 양면이 볼록한 타원형 필름코팅정 | (주)글락소스미스클라인 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201503689/EE) | 유효 |

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-abacavir_sulfate-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Abacavir Sulfate의 자료에는 허가 3건이 있고, 그중 2건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M262968]아바카비르황산염 | 1 |
| 주성분 (MFDS 원문) | [M262968]아바카비르황산염\|[M086332]라미부딘\|[M279128]돌루테그라비르나트륨(미분화) | 1 |
| 업체 | (주)글락소스미스클라인 | 2 |
| 제형 구성 | 단일제 | 1 |
| 제형 구성 | 복합제 | 1 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 2건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-abacavir_sulfate-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
지지 근거는 병용요법을 평가한 체외 연구 1편뿐이고, 임상시험은 없으며 abacavir 단독의 기여도도 확인되지 않았습니다. 따라서 현재로서는 개발을 진행하기에 근거가 부족합니다.

**진행하려면 필요한 것:**
- abacavir 단독으로 FIV 복제 억제 효과를 평가하는 체외 및 고양이 대상 전임상 연구
- 허가 문서의 경고 및 금기 등 안전성 정보 확보와 검토
- 상세한 약물 작용 기전(MOA) 데이터 보완
- 고양이에서의 약동학 및 안전성 자료 (수의학적 적용을 고려하는 경우)
- 투여 경로와 제형의 적합성 평가

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 (2026-12-01 수정, 이전 판은 기록에 보존) | [ChEMBL CHEMBL4303288 (abacavir sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4303288) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 2건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

