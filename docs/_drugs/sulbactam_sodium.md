---
layout: default
title: Sulbactam Sodium
parent: 모델 예측만 (L5)
nav_order: 877
evidence_level: L5
indication_count: 1
drugbank_id: DB09324
monitor_inn: "Sulbactam"
predicted_indications: ["bacterial arthritis"]
last_modified_at: 2026-12-19
description: "Sulbactam Sodium: 예측 신규 적응증 세균성 관절염 (bacterial arthritis) (근거 수준 L5). 기존 적응증: MFDS 허가사항(PDF) 참조"
---

# Sulbactam Sodium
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

## Sulbactam Sodium: 세균성 관절염 (bacterial arthritis)
{: .text-alpha }

## 한 문장 요약

Sulbactam Sodium은 비가역적 베타락타마제 억제제로, 주로 베타락탐계 항생제와의 복합제 형태로 사용됩니다.
TxGNN 모델은 **세균성 관절염(bacterial arthritis)**에 효과가 있을 수 있다고 예측합니다.
다만 이 질환을 직접 연구한 임상시험은 없고, 증례 보고 중심의 문헌만 있어 근거는 제한적입니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700497/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201003603/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200600295/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200903857/EE); [MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200300218/EE);  |
| 예측 신규 적응증 | 세균성 관절염 (bacterial arthritis) |
| TxGNN 예측 점수 | 0.9979 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 20건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 ampicillin and sulbactam(Sulbactam Sodium 함유 복합제) 처방 정보(Prescribing Information)의 “Mechanism of Action” 항목에 따르면(비공식 번역): “무세포 세균계를 이용한 생화학적 연구에서, 페니실린 및 세팔로스포린에 내성인 미생물에서 발견되는 광범위한 베타-락타마아제가 설박탐에 의해 비가역적으로 저해되는 것으로 나타났다. 설박탐 단독으로는 나이세리아과(Neisseriaceae)를 제외하고는 유용한 항균 활성이 거의 없으나, 전체 생물체 연구에서 설박탐은 베타-락타마아제 생성 균주에 대한 암피실린의 활성을 회복시키는 것으로 나타났다.” 영어 원문: "A wide range of beta-lactamases found in microorganisms resistant to penicillins and cephalosporins have been shown in biochemical studies with cell free bacterial systems to be irreversibly inhibited by sulbactam. Although sulbactam alone possesses little useful antibacterial activity except against the Neisseriaceae, whole organism studies have shown that sulbactam restores ampicillin activity against beta-lactamase producing strains." ([DailyMed: ampicillin and sulbactam prescribing information, Avenacy, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4446d4c8-056d-4bc3-8f58-21255b063398), 버전 2026-11-12; 확인일 2026-12-19). 알려진 정보에 따르면 Sulbactam은 베타락타마제를 비가역적으로 억제하며, 일부 세균(예: 아시네토박터 바우마니)에는 자체 항균 활성도 있습니다. 한국에서는 모두 복합제(암피실린 또는 세포페라존과의 조합)로 허가되어 있습니다.

베타락탐 항생제와 함께 쓰면 베타락타마제를 생성하는 세균까지 치료 범위가 넓어집니다. 이런 세균에는 세균성(화농성) 관절염의 원인균인 메티실린 감수성 황색포도알균, Kingella kingae, 혐기성균 등이 포함됩니다. 따라서 기전상 그럴듯한 예측입니다.

다만 세균성 관절염은 새로운 질환 영역이라기보다 항생제 본래의 치료 범위에 가까워, 전형적인 약물 재창출 대상으로 보기는 어렵습니다. 점수는 계산에 의한 예측일 뿐 임상 근거를 대체하지 못합니다.

## 문헌 근거

관련 문헌은 대부분 증례 보고이며, 무작위 대조시험은 없습니다. 암피실린/설박탐이 실제로 사용된 사례를 중심으로 선별했습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [25767700](https://pubmed.ncbi.nlm.nih.gov/25767700/) | 2015 | 증례 보고 | Clin Case Rep | 성인 남성의 원발성 수막구균 관절염에서 암피실린/설박탐 18일 정맥 투여로 치료 성공 |
| [9263167](https://pubmed.ncbi.nlm.nih.gov/9263167/) | 1997 | 증례 보고 | J Rheumatol | 고양이 물림 후 Pasteurella 감염성 관절염과 통풍 동반 환자를 암피실린/설박탐, 관절 흡인, 관절 내 스테로이드로 치료해 회복 |
| [6094857](https://pubmed.ncbi.nlm.nih.gov/6094857/) | 1984 | 임상 연구 | Jpn J Antibiot | 소아 11명(폐렴, 무릎 급성 화농성 관절염 1명, 요로감염)에서 설박탐/세포페라존 전체 유효율 100% |
| [34851853](https://pubmed.ncbi.nlm.nih.gov/34851853/) | 2021 | 시험관 연구 | Am J Vet Res | 소 연골세포의 황색포도알균 유발 패혈성 관절염 모델에서 PRP, 암피실린-설박탐, 병용 효과 평가 |
| [36550469](https://pubmed.ncbi.nlm.nih.gov/36550469/) | 2022 | 증례 보고 | BMC Infect Dis | Ureaplasma parvum 패혈성 관절염 환자의 고암모니아혈증 보고 |
| [36533253](https://pubmed.ncbi.nlm.nih.gov/36533253/) | 2022 | 증례 보고 | Infect Drug Resist | 성인의 Brucella melitensis 재발성 발목 관절염 |
| [25648871](https://pubmed.ncbi.nlm.nih.gov/25648871/) | 2015 | 증례 보고 | Unfallchirurg | 수막구균에 의한 원발성 무릎 패혈성 관절염 |
| [36728824](https://pubmed.ncbi.nlm.nih.gov/36728824/) | 2023 | 시험관 감수성 연구 | Pediatr Infect Dis J | Kingella kingae 균주에 대한 ceftaroline의 시험관 활성 |

<!-- review:begin kr-lt-20261225-sulbactam_sodium-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Sulbactam Sodium을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT00368537](https://clinicaltrials.gov/study/NCT00368537) | Study Comparing the Safety and Efficacy of Tigecycline With Ampicillin-Sulbactam or Amoxicillin-Clavulanate to Treat Skin Infections | Phase 4 | Completed | 550 | Daejeon · Incheon · Seoul | 2006-09 – 2008-09 |
| [NCT03894046](https://clinicaltrials.gov/study/NCT03894046) | Study to Evaluate the Efficacy and Safety of Intravenous Sulbactam-ETX2514 in the Treatment of Patients With Infections Caused by Acinetobacter Bauman… | Phase 3 | Completed | 207 | Entasis Research Site · Entasis Research Site 1 · Entasis Research Site 2 | 2019-09-05 – 2021-07-26 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 2건이 확인되었고 그중 2건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-sulbactam_sodium-1 -->

## 한국 시판 정보

한국에는 Sulbactam 단일제 허가는 없고, 확인된 허가증 20건이 모두 복합제입니다(암피실린 또는 세포페라존 병용). 허가증 수는 최소 20건이며 목록이 일부일 수 있습니다. 허가 적응증 텍스트는 문서 링크로만 제공되어 요약하지 않았습니다. 복합제 허가는 단일 성분의 허가 현황을 설명하는 근거로 사용하지 않습니다.

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 197900577 | 루카신주사750밀리그램(설박탐나트륨,암피실린나트륨) | 백색내지 회백색의 결정성 분말이 충진된 바이알 주사제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197900577/EE) | 유효 |
| 197900578 | 루카신주사1.5그램(설박탐나트륨·암피실린나트륨) | 백색내지 회백색의 결정성 분말이 충진된 바이알 주사제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/197900578/EE) | 유효 |
| 199400281 | 콤비신주 | 백색 내지 미황색의 덩어리 또는 분말이 든 동결건조바이알제 | 삼성제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199400281/EE) | 유효 |
| 199700060 | 박타신주1.5그램(설박탐나트륨,암피실린나트륨) | 백색-회백색의 분말이 충진된 바이알 주사제 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199700060/EE) | 유효 |
| 199700061 | 박타신주750밀리그램(설박탐나트륨, 암피실린나트륨) | 백색-회백색의 분말이 충진된 바이알 주사제 | 신풍제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199700061/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-sulbactam_sodium-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Sulbactam Sodium의 자료에는 허가 20건이 있고, 그중 20건이 유효하며 0건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M020307]설박탐나트륨\|[M020092]암피실린나트륨 | 10 |
| 주성분 (MFDS 원문) | [M020307]설박탐나트륨\|[M020181]세포페라존나트륨 | 4 |
| 주성분 (MFDS 원문) | [M020307]설박탐나트륨\|[M020192]피페라실린나트륨 | 4 |
| 주성분 (MFDS 원문) | [M257132]설박탐나트륨\|[M020192]피페라실린나트륨 | 1 |
| 주성분 (MFDS 원문) | [M020181]세포페라존나트륨\|[M020307]설박탐나트륨 | 1 |
| 업체 | 삼성제약(주) | 3 |
| 업체 | (주)동구바이오제약 | 2 |
| 업체 | 삼진제약(주) | 2 |
| 업체 | 신풍제약(주) | 2 |
| 업체 | 건일제약(주) | 2 |
| 업체 | 그 밖에 8종 | 9 |
| 제형 구성 | 복합제 | 20 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 20건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-sulbactam_sodium-1 -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
기전상 타당성은 있으나, 세균성 관절염을 직접 대상으로 한 임상시험이 없고 문헌도 증례 보고와 시험관 연구가 대부분입니다. 작용 기전과 안전성 정보도 부족해 현재는 보류가 적절합니다.

**진행하려면 필요한 것:**
- 허가사항(경고, 금기)의 확보와 안전성 검토
- 작용 기전 데이터 보완
- 세균성 관절염에서 암피실린/설박탐 또는 설박탐 병용요법을 평가한 임상 자료 확보
- 암피실린 및 세포페라존 병용 제제별 적응증 확인

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-12-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: ampicillin and sulbactam prescribing information, Avenacy, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4446d4c8-056d-4bc3-8f58-21255b063398) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 20건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 2건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

