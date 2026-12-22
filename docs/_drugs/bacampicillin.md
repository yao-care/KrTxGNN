---
layout: default
title: Bacampicillin
parent: 모델 예측만 (L5)
nav_order: 118
drugbank_id: DB01602
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Bacampicillin: 예측 신규 적응증 후두개염 (Epiglottitis) (근거 수준 L5). 기존 적응증: 황색포도구균, 표피포도구균, 화농연쇄구균, 장구균, 폐렴구균, 대장균, 프로테우스·미라빌리스…"
monitor_inn: "Bacampicillin"
predicted_indications: ["epiglottitis", "abdominal ectopic pregnancy", "celiac trunk compression syndrome", "abdominal cystic lymphangioma", "lymph node palisaded myofibroblastoma", "sacrum chordoma", "disease of retroperitoneum", "disease of uterine broad ligament", "urethral disease", "disease of peritoneum"]
---

# Bacampicillin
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

## Bacampicillin: 세균 감염증에서 후두개염으로
{: .text-alpha }

## 한 문장 요약

Bacampicillin은 암피실린의 전구약물(prodrug)인 아미노페니실린계 항생제로, 한국 허가 자료에는 수출용 정제(펜굿정250밀리그램)가 있습니다(허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표 참조). TxGNN 모델은 **후두개염(epiglottitis)**에 효과가 있을 수 있다고 예측하지만, 현재 이를 직접 지지하는 **임상시험은 0건, 문헌도 0편**이어서 모델 예측 단계(L5)에 머물러 있습니다.

<!-- review:begin kr-lic-20261201s-bacampicillin-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Bacampicillin은 암피실린의 전구약물(prodrug)인 아미노페니실린계 항생제로, 한국에서 수출용 정제(펜굿정250밀리그램)로 허가되어 있습니다.” 정정: 원래 문장은 허가 건수나 허가 상태를 고정해서 적었습니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료는 매주 갱신되어 이런 문장은 사실과 달라질 수 있으므로, 건수와 상태를 쓰지 않도록 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 각 허가의 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201s-bacampicillin-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 황색포도구균, 표피포도구균, 화농연쇄구균, 장구균, 폐렴구균, 대장균, 프로테우스·미라빌리스, 인플루엔자균, 임균 중 암피실린 감성균에 대한 하기감염증 1) 편도염, 인후두염, 기관지염, 폐렴, 부비강염, 중이염 2) 성홍열 3) 절·절종증·양, 모낭염, 농가진, 농피증, 피하농양… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100105/EE)) |
| 예측 신규 적응증 | 후두개염 (Epiglottitis) |
| TxGNN 예측 점수 | 0.9992 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 허가되었으나 미시판 (수출용 허가만 유효: 1건 / 전체 2건) |
| 허가증 수 | 2건 (국내 0건 · 유효 0건 / 수출용 2건 · 유효 1건) |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

ChEMBL(EMBL-EBI)에 등록된 Bacampicillin의 작용 기전(비공식 번역): “세균 페니실린 결합 단백질 억제제”. 영어 원문: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL1200965 (bacampicillin hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200965), CC BY-SA 3.0; 확인일 2026-12-01). 알려진 정보에 따르면 Bacampicillin은 체내에서 암피실린으로 가수분해되는 전구약물이며, 암피실린은 세포벽 합성을 억제하는 베타락탐계 항생제입니다. 후두개염의 전형적인 원인균인 *Haemophilus influenzae*와 연쇄구균에 활성이 있어 기전상 연관성은 그럴듯합니다.

다만 이 연관성은 생물학적 개연성 수준일 뿐 실제 근거는 TxGNN 예측뿐입니다. 현재 표준 치료는 3세대 세파로스포린이나 암피실린-설박탐이며, 베타락타마제 생성 *H. influenzae*가 많아 단독 암피실린 계열은 제한적입니다. 또한 암피실린 계열은 이미 확립된 항균제이므로, 이 예측은 새로운 재창출이라기보다 기존 약물 계열의 용도 범위에 가깝습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

현재 후두개염 관련 문헌이 없습니다.

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200100105 | 펜굿정250밀리그램(바캄피실린염산염) (수출용) | 백색의 필름코팅정제이다 | (주)종근당 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200100105/EE) | 유효 |

위 표는 허가 2건 중 1건입니다.

<!-- licenses:end -->

제조사는 (주)종근당입니다.

## 안전성 고려사항

- **약물 상호작용**: 총 34건의 상호작용이 조회되었으며, 이 중 주요 항목은 다음과 같습니다.
  - 중등도(Moderate): 
    - H2 차단제: 파모티딘, 라니티딘, 시메티딘, 니자티딘
    - 양성자펌프억제제: 오메프라졸, 에소메프라졸, 란소프라졸, 덱슬란소프라졸, 라베프라졸, 판토프라졸
    - 테트라사이클린계: 독시사이클린, 미노사이클린, 테트라사이클린
    - 제산제·무기질: 탄산칼슘, 수산화알루미늄, 탄산마그네슘, 수산화마그네슘
    - 기타: 발살라자이드, 피코설페이트
  - 경미(Minor): 클래리트로마이신

  ※ 위 목록은 조회된 34건 중 일부 항목만 제시된 것입니다.

그 외 경고·금기 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
후두개염 예측은 TxGNN 점수(0.9992)만 있고 임상시험과 문헌이 전혀 없습니다. 또한 베타락타마제 생성 *H. influenzae* 문제로 현재 표준 치료를 대체하기 어렵고, 암피실린 계열의 기존 용도 범위에 가까워 재창출로서의 새로움도 제한적입니다.

**진행하려면 필요한 것:**
- 허가사항(PDF) 확보를 통한 기존 적응증, 경고 및 금기 정보 확인
- 상세한 약물 작용 기전(MOA) 데이터 확보
- 후두개염에서 Bacampicillin 또는 암피실린의 효능을 평가한 임상·문헌 근거 수집
- 원인균(*H. influenzae*)의 국내 베타락타마제 내성률 확인 및 표준 치료 대비 이점 검토

> 참고: 상위 10개 예측 중 요로 질환(urethral disease)만 1989년 소규모 예비 연구 1건(PMID 2921050, 비임질성 요도염 남성 84명 대상)이 있으나, 클라미디아 등 원인균에 대한 아미노페니실린의 감수성이 제한적이어서 기전상 의문이 있으며 테트라사이클린·마크로라이드가 표준 치료입니다. 나머지 예측(복강 내 자궁외임신, 척삭종 등)은 타당한 기전적 연결이 없으며, 이 점수는 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 유사성을 반영한 것일 수 있고 생물학적 근거는 아닙니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-01 | „수출용 정제로 허가되어 있음“ → 허가 자료에 있음 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-01 | “작용 기전 데이터가 없습니다” 문장을 ChEMBL 데이터베이스 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [ChEMBL CHEMBL1200965 (bacampicillin hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200965) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

