---
layout: default
title: Talc
parent: 모델 예측만 (L5)
nav_order: 715
evidence_level: L5
indication_count: 10
drugbank_id: DB09511
last_modified_at: 2026-11-24
description: "Talc: 예측 신규 적응증 혈전성 질환 (thrombotic disease) (근거 수준 L5). 기존 적응증: 악성 흉막삼출의 재발방지"
monitor_inn: "Talc"
predicted_indications: ["thrombotic disease", "exostosis", "rheumatoid arthritis", "bronchitis", "heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "vein disease", "fibromyalgia", "myositis fibrosa"]
---

# Talc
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

## Talc: 흉막 질환 치료제에서 혈전성 질환으로 (예측 신뢰도 낮음)
{: .text-alpha }

## 한 문장 요약

Talc(활석)은 한국에서 스테리탤크파우더(흉막 내 투여용 분말) 외에 활석을 함유한 한약 복합제(방풍통성산·저령탕·거풍지보단 등의 과립·정제·환제)로도 허가되어 있으며, 허가 적응증 원문은 데이터상 링크로만 제공되어 구체적인 문구는 확인되지 않았습니다.
TxGNN 모델은 **혈전성 질환(thrombotic disease)**에 효과가 있을 수 있다고 예측하지만, 현재 이 예측을 지지하는 **임상시험은 0건**이며 관련 문헌 10편은 대부분 talc이 혈전·색전을 **유발**한다는 내용입니다.

<!-- review:begin kr-lic-20261201f-talc-1 -->

> **검토 정정 (2026-12-01)**: 원래 문장: “Talc(활석)은 한국에서 주사제 분말(스테리탤크파우더)로 허가·시판 중이며,” 정정: 원래 문장은 일부 허가 품목만 보고 제형을 단정하거나 일부 제형만 적었습니다. 같은 성분의 허가 품목 전체(원래 수집 규칙으로 집계된 품목; 식품의약품안전처 품목허가 상세 자료 2026-03과 현행 nedrug 허가 목록)의 제형으로 확인해 고쳤습니다(2026-12-01 검토). 최신 허가 건수와 상태는 빠른 개요와 「한국 시판 정보」의 표에 있습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261201f-talc-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 악성 흉막삼출의 재발방지 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201507727/EE)) |
| 예측 신규 적응증 | 혈전성 질환 (thrombotic disease) |
| TxGNN 예측 점수 | 0.9985 |
| 근거 수준 | L5 (전임상·기전 수준이며, 치료 효과를 지지하는 근거는 없음) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 18건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Talc 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “흉막강 내에 주입된 탈크는 염증 반응을 일으키는 것으로 여겨진다. 이 반응은 장측 흉막과 벽측 흉막의 유착을 촉진하여 흉막 내 공기 또는 체액의 재축적을 방지한다.” 영어 원문: "Talc instilled into the pleural cavity is thought to result in an inflammatory reaction. This reaction promotes adherence of the visceral and parietal pleura to prevent reaccumulation of pleural air or fluid." ([DailyMed: Steritalc 2G (talc) prescribing information, Novatech SA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c94e51d9-beef-4b06-e053-2a95a90a754a), 버전 2025-06-25; 확인일 2026-11-19). 따라서 기전 기반으로 혈전성 질환 적용 가능성을 뒷받침할 수 없습니다.

검토된 문헌은 오히려 반대 방향을 가리킵니다. 불법 정맥주사 약물 남용에서 유입된 talc은 폐색전, 육아종증, 혈관혈전성 폐고혈압, 망막·뇌 미세색전을 일으킨 것으로 보고되었습니다. 즉 높은 TxGNN 점수는 치료 효과가 아니라 TxGNN 모델(딥러닝)이 관련 질환 사이에서 학습한 **유사성**을 반영했을 가능성이 크며, 생물학적 근거를 뜻하지 않습니다.

따라서 이 예측은 치료 가설로서 타당성이 낮으며, 안전성 측면에서 오히려 금기에 해당할 수 있습니다.

## 임상시험 근거

현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

모든 문헌이 사례 보고·사례 시리즈·리뷰 수준이며, talc의 혈전 치료 효과를 보여주는 연구는 없습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [7756380](https://pubmed.ncbi.nlm.nih.gov/7756380/) | 1995 | Review | Curr Opin Oncol | 흉곽 내 악성종양 합병증 리뷰. 정맥 접근 기구 사용에 따른 상대정맥 혈전증 증가를 언급 |
| [1784766](https://pubmed.ncbi.nlm.nih.gov/1784766/) | 1991 | 사례 보고 | Rev Clin Esp | 정맥주사 약물 중독자에서 talc 등에 의한 폐혈관 혈전 및 이물 육아종 |
| [4854601](https://pubmed.ncbi.nlm.nih.gov/4854601/) | 1974 | 사례 시리즈 | J Can Assoc Radiol | 약물 중독자의 talc 육아종증과 혈관혈전성 폐고혈압 |
| [7387487](https://pubmed.ncbi.nlm.nih.gov/7387487/) | 1980 | 사례 보고 | Arch Neurol | 정맥주사 후 talc 전신 육아종증과 연수 허혈성 경색 |
| [4692998](https://pubmed.ncbi.nlm.nih.gov/4692998/) | 1973 | 사례 보고 | Am J Med Sci | 약물 남용자의 talc 망막·뇌 미세색전 |
| [6893924](https://pubmed.ncbi.nlm.nih.gov/6893924/) | 1981 | 사례 보고 | Arch Pathol Lab Med | 정맥주사된 미세결정 셀룰로오스에 의한 폐색전·육아종증. 주된 혈관 병변은 혈전증 |
| [23700302](https://pubmed.ncbi.nlm.nih.gov/23700302/) | 2013 | 사례 보고 | Dtsch Med Wochenschr | 헤로인·플루니트라제팜 정맥주사 후 급성 우심부전 |
| [8537192](https://pubmed.ncbi.nlm.nih.gov/8537192/) | 1995 | 사례 시리즈 | Int Ophthalmol | 망막 분지 정맥폐쇄에서 중심와 무혈관대 확대. talc 망막병증도 혈관폐쇄 질환으로 언급 |
| [35648447](https://pubmed.ncbi.nlm.nih.gov/35648447/) | 2022 | 사례 보고 | Tex Heart Inst J | 잠재 대장암 관련 혈전증(Trousseau 증후군). talc과 직접 관련 없음 |
| [8010794](https://pubmed.ncbi.nlm.nih.gov/8010794/) | 1994 | 사례 시리즈 | Ann Thorac Surg | 흉강경 수술을 이용한 유미흉 치료. 혈전 적응증과 무관 |

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201507727 | 스테리탤크파우더(탤크) | 흰색 또는 회백색 분말이 갈색 바이알에 든 주사제 | 주식회사에스피씨코리아 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201507727/EE) | 유효 |

위 표는 허가 최소 20건 중 1건입니다.

<!-- licenses:end -->

## 안전성 고려사항

안전성 정보는 허가사항을 참조하세요.

다만 검토된 문헌에서는 정맥 내로 유입된 talc이 폐색전, 육아종증, 혈관혈전성 폐고혈압, 망막·뇌 미세색전과 연관된 것으로 보고되었습니다. 혈전성 질환 환자에게 talc을 사용하는 것은 안전성 측면에서 부적절할 수 있습니다.

## 결론 및 다음 단계

**결정: Hold**

**사유:**
혈전성 질환에 대한 임상시험이 없고, 문헌은 talc이 혈전·색전을 일으킨다는 부작용 보고가 중심입니다. 높은 모델 점수는 치료 효과가 아닌 부작용과의 연관성을 반영한 것으로 보이며, 치료 기전을 뒷받침하는 근거가 없습니다.

**진행하려면 필요한 것:**
- 허가사항(첨부문서)에서 기존 적응증, 경고 및 금기 확인
- 작용 기전(MOA) 데이터 확보
- 혈전성 질환에서 talc의 치료적 효과를 보여주는 전임상 또는 임상 근거
- 혈전 유발 위험에 대한 별도 안전성 평가

참고로 2~10위 예측(외골종, 류마티스 관절염, 기관지염, 헤파린 보조인자 2 결핍증, 인자 V 과다 혈전증, 항트롬빈 결핍증 2형, 정맥 질환, 섬유근육통, 섬유성 근염)도 모두 Hold이며, 이 중 다수는 임상시험·문헌이 전혀 없거나 talc이 원인으로 보고된 부작용 문헌만 있습니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Steritalc 2G (talc) prescribing information, Novatech SA](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c94e51d9-beef-4b06-e053-2a95a90a754a) |
| 2026-12-01 | 제형: 스테리탤크파우더 외에 한약 복합제 | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보 (품목허가 상세 자료 2026-03, 현행 허가 목록)](https://nedrug.mfds.go.kr/searchDrug) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

