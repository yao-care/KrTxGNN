---
layout: default
title: Streptomycin Sulfate
parent: 모델 예측만 (L5)
nav_order: 967
evidence_level: L5
indication_count: 10
drugbank_id: DB01082
monitor_inn: "Streptomycin"
predicted_indications: ["conjunctivitis", "postinfectious vasculitis", "post-bacterial disorder", "post-infectious syndrome", "infective urethral stricture", "otitis externa", "Chagas cardiomyopathy", "infection-related hemolytic uremic syndrome", "Lyme disease", "infectious otitis interna"]
last_modified_at: 2026-12-20
description: "Streptomycin Sulfate: 예측 신규 적응증 결막염 (conjunctivitis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Streptomycin Sulfate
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

## Streptomycin Sulfate: 결막염 (conjunctivitis)
{: .text-alpha }

## 한 문장 요약

Streptomycin Sulfate는 세균의 30S 리보솜 소단위를 억제하는 아미노글리코사이드 계열 항생제입니다. TxGNN 모델은 **결막염(conjunctivitis)**에 효과가 있을 수 있다고 예측하지만, 현재 직접적인 임상시험은 없고 증례 보고와 리뷰 위주의 문헌만 있어 근거는 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200511667/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196100002/EE) |
| 예측 신규 적응증 | 결막염 (conjunctivitis) |
| TxGNN 예측 점수 | 0.9987 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 2건 / 전체 2건) |
| 허가증 수 | 2건 (유효 2건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Streptomycin Sulfate의 작용 기전(비공식 번역): “세균 70S 리보솜 억제제”. 영어 원문: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL3184791 (streptomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3184791), CC BY-SA 3.0; 확인일 2026-12-20). 알려진 정보에 따르면 Streptomycin은 세균 30S 리보솜 소단위를 억제하는 살균성 아미노글리코사이드 계열 항생제입니다. 따라서 세균성 결막염과의 연관성은 기전상 가능성이 있습니다.

특히 드문 인수공통 감염 원인에서 연관성이 보입니다. 토끼열균(Francisella tularensis)에 의한 파리노 눈샘증후군(Parinaud oculoglandular syndrome)이나 브루셀라 각결막염이 그 예입니다. 다만 안과 국소 투여는 확립되어 있지 않으며, 일반적인 결막염에는 토브라마이신 같은 다른 약제가 선호됩니다.

검색된 문헌 중 결막염 자체를 직접 대상으로 스트렙토마이신 효능을 평가한 연구는 없습니다. 대부분 다른 질환의 사례, 항생제 감수성 조사, 타 약제(토브라마이신) 리뷰입니다. 이 때문에 근거 수준은 L5로 판정했습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [38298538](https://pubmed.ncbi.nlm.nih.gov/38298538/) | 2023 | Review | Front Microbiol | 야토병의 실험 및 임상 치료 자료 정리. 결막염 형태 포함 |
| [3317953](https://pubmed.ncbi.nlm.nih.gov/3317953/) | 1987 | Review | Surv Ophthalmol | 안과 영역의 토브라마이신 리뷰. 아미노글리코사이드 계열 개요 |
| [19941479](https://pubmed.ncbi.nlm.nih.gov/19941479/) | 2010 | Review | Curr Med Chem | 방치된 세균 감염병(부룰리 궤양, 트라코마) 리뷰 |
| [38941282](https://pubmed.ncbi.nlm.nih.gov/38941282/) | 2024 | Case report | Am J Case Rep | 토끼열균에 의한 파리노 눈샘증후군 증례 |
| [6789462](https://pubmed.ncbi.nlm.nih.gov/6789462/) | 1981 | Case report | S Afr Med J | 브루셀라 백신 노출 후 각결막염. 테트라사이클린, 코트리목사졸, 스트렙토마이신 전신 치료 병행 |
| [19584516](https://pubmed.ncbi.nlm.nih.gov/19584516/) | 2009 | Case report | Indian J Med Microbiol | 가족 내 야토병 증례 |
| [11228320](https://pubmed.ncbi.nlm.nih.gov/11228320/) | 2001 | Case report | Am J Ophthalmol | 야생 토끼 접촉 후 파리노 눈샘증후군 |
| [21484175](https://pubmed.ncbi.nlm.nih.gov/21484175/) | 2011 | Cohort | J Ophthalmic Inflamm Infect | 나이지리아 결막염 원인균 분포와 항생제 내성 양상 |
| [22639311](https://pubmed.ncbi.nlm.nih.gov/22639311/) | 2012 | Cohort | Mikrobiyol Bul | 터키 코니아 지역 야토병 35례의 임상 양상 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 196100002 | 종근당황산스트렙토마이신주(스트렙토마이신황산염) | 흰색 또는 연한 노란색의 덩어리 또는 가루가 든 무색투명한 바이알 주사제 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/196100002/EE) | 유효 |
| 200511667 | 옵티졸지에스액 | 엷은 황적색의 투명한 액이 든 무색투명한 바이알 | (주)제니스팜 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200511667/EE) | 유효 |

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
결막염을 직접 대상으로 한 임상시험이나 문헌이 없고, 근거는 드문 인수공통 감염의 증례 보고와 일반 리뷰에 한정됩니다. 일반 결막염에는 이미 선호되는 안과용 항생제가 있어 근거 수준은 L5입니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기)과 작용 기전 데이터 확보
- 결막염에서 스트렙토마이신의 효능과 안전성을 직접 평가한 연구 확인
- 안과 국소 투여 가능성과 제형 적합성 검토 (현재 국내 허가 제형은 주사제와 액제)
- 아미노글리코사이드 계열의 독성(이독성, 신독성) 고려한 위험·이익 평가

<!-- review:begin log -->

## 검토 기록

아래는 이 페이지의 검토 기록입니다. 작용 기전 자료가 없다는 문장을 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다. 모델 예측, 근거 수준, 결론은 다시 쓰지 않았습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL3184791 (streptomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3184791) |
| 2026-12-20 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL3184791 (streptomycin sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3184791) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

