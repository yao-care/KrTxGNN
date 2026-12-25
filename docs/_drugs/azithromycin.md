---
layout: default
title: Azithromycin
parent: 모델 예측만 (L5)
nav_order: 116
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-08
description: "Azithromycin: 예측 신규 적응증 고아밀라제혈증 (Hyperamylasemia) (근거 수준 L5). 기존 적응증: ○ 유효균종 황색포도구균, 폐렴연쇄구균, 스트렙토콕쿠스 피오게네스(그룹 A-베타-용혈성), 기타연쇄구균…"
monitor_inn: "AZITHROMYCIN"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "punctate epithelial keratoconjunctivitis", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder"]
---

# Azithromycin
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

## Azithromycin: 세균 감염에서 고아밀라제혈증으로
{: .text-alpha }

## 한 문장 요약

Azithromycin은 마크로라이드계 항생제로, 한국에서 단일제로 허가되어 시판 중입니다(허가 건수는 빠른 개요 참조. 허가증 원문은 링크로만 제공되어 구체적 적응증 문구는 확인되지 않았습니다).
TxGNN 모델은 **고아밀라제혈증(hyperamylasemia)**에 효과가 있을 수 있다고 예측하지만, 이 예측을 지지하는 **임상시험과 문헌은 0건**입니다.
고아밀라제혈증은 치료 대상 질환이라기보다 검사 소견이어서 재창출 후보로서의 타당성이 낮습니다.

<!-- review:begin kr-lic-20261124b-azithromycin-1 -->

> **검토 정정 (2026-11-24)**: 원래 문장: “Azithromycin은 마크로라이드계 항생제로, 한국에서 단일제 3건이 허가되어 시판 중입니다(허가증 원문은 링크로만 제공되어 구체적 적응증 문구는 확인되지 않았습니다).” 식품의약품안전처 의약품안전나라(nedrug) 허가 자료(2026-11-23 데이터) 기준으로 수정했습니다: 허가 건수가 자료와 맞지 않아, 건수를 쓰지 않고 빠른 개요와 「한국 시판 정보」의 표를 가리키도록 고쳤습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261124b-azithromycin-1 -->

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | ○ 유효균종 황색포도구균, 폐렴연쇄구균, 스트렙토콕쿠스 피오게네스(그룹 A-베타-용혈성), 기타연쇄구균, 인플루엔자균, 파라인플루엔자균, 카타르구균, 박테로이드 프라질리스, 대장균, 백일해균, 파라백일해균, 보렐리아 부르그도르페리, 연성하감균, 임균, 클라미디아 트라코마티스… ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200903777/EE)) |
| 예측 신규 적응증 | 고아밀라제혈증 (Hyperamylasemia) |
| TxGNN 예측 점수 | 0.9981 |
| 근거 수준 | L5 |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Hold |

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Azithromycin 처방 정보(Prescribing Information)의 “Mechanism of Action” 및 “Microbiology” 항목에 따르면(비공식 번역): “아지트로마이신은 마크로라이드계 항균제이다. […] 아지트로마이신은 감수성 미생물의 50S 리보솜 소단위의 23S rRNA에 결합하여 세균의 단백질 합성을 억제하고 50S 리보솜 소단위의 조립을 저해함으로써 작용한다.” 영어 원문: "Azithromycin is a macrolide antibacterial drug. […] Azithromycin acts by binding to the 23S rRNA of the 50S ribosomal subunit of susceptible microorganisms inhibiting bacterial protein synthesis and impeding the assembly of the 50S ribosomal subunit." ([DailyMed: Zithromax (azithromycin dihydrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d24bacb-feff-4c6a-b8df-625e1435387a), 버전 2026-09-09; 확인일 2026-11-19). 알려진 정보에 따르면 Azithromycin은 마크로라이드계 항생제로, 세균 감염 치료에 사용되는 약물입니다.

고아밀라제혈증은 혈중 아밀라제 수치가 높아진 검사 소견으로, 췌장염, 신부전, 침샘 질환 등 다양한 원인에서 나타납니다. 이 소견 자체를 표적으로 하는 항균 또는 면역조절 기전은 뚜렷하지 않으며, 이번 데이터에서도 두 질환을 연결할 기전적 근거는 확인되지 않았습니다. 따라서 이 예측 점수(0.9981)는 TxGNN 모델(딥러닝)에서 나온 것이며, 모델이 관련 질환 사이에서 학습한 유사성을 반영할 수 있을 뿐 생물학적 근거는 아닙니다.

참고로 TxGNN 점수 순위 상위 10개 예측 중에서는 다음 항목이 상대적으로 근거가 있었습니다. 다만 이들도 직접적인 임상 근거는 아닙니다.
- **단클론 감마글로불린병증(monoclonal gammopathy)**: 마크로라이드가 골수종 세포에서 자가포식을 차단하고 bortezomib 감수성을 높인다는 전임상 연구(PMID 23546223)가 있습니다.
- **패혈성 흑사병(septicemic plague)**: *Yersinia pestis*에 대한 시험관 내 활성 연구가 있으나, 해당 연구에서는 azithromycin의 활성이 낮았다고 보고되었습니다(PMID 8540736).
- **선천성 혈액 질환(겸상적혈구병)**: 급성 흉부 증후군 예방 및 폐기능 개선 시험 2건이 있었으나 모두 등록 0명으로 철회되었습니다.

## 임상시험 근거

고아밀라제혈증에 대해 현재 관련 임상시험 등록이 없습니다.

## 문헌 근거

고아밀라제혈증에 대해 현재 관련 문헌이 없습니다.

<!-- review:begin kr-lt-20261225-azithromycin-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Azithromycin을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT07306234](https://clinicaltrials.gov/study/NCT07306234) | Doxycycline vs. Macrolide for MRMP (DOMINO) | Phase 4 | Not Yet Recruiting | 208 | Department of Pediatrics, Pusan National University School of Medicine, Pusan National University Children's Hospital, Yangsan, Republic of Korea · Department of Pediatrics, Gyeongsang National University College of Medicine, Gyeongsang National University Changwon Hospital, Changwon, Republic of Korea · Department of Pediatrics, Chosun University College of Medicine, Chosun University Hospital, Gwangju, Republic of Korea 외 10곳 | 2026-03-01 – 2029-02-28 |
| [NCT00883818](https://clinicaltrials.gov/study/NCT00883818) | Microorganism in Overactive Bladder Patients | Phase 4 | Completed | 84 | Inha University College of Medicine · Kangnam St. Mary's Hospital, The Catholic University of Korea · Asan Medical Center, Ulsan College of Medicine | 2007-01 – 2007-12 |
| [NCT04677569](https://clinicaltrials.gov/study/NCT04677569) | Study to Evaluate ALIS (Amikacin Liposome Inhalation Suspension) in Participants With Nontuberculous Mycobacterial Lung Infection Caused by Mycobacter… | Phase 3 | Completed | 425 | KOR008 · KOR005 · KOR007 외 6곳 | 2021-04-01 – 2026-01-15 |
| [NCT06082037](https://clinicaltrials.gov/study/NCT06082037) | A Study to Test How Effective Belumosudil Tablets Are for Treating Adult Participants With Chronic Lung Allograft Dysfunction | Phase 3 | Recruiting | 180 | Investigational Site Number : 4100004 · Investigational Site Number : 4100002 · Investigational Site Number : 4100001 외 1곳 | 2023-10-10 – 2030-10-01 |
| [NCT04677543](https://clinicaltrials.gov/study/NCT04677543) | Validation of Patient Reported Outcome Measures in Participants With Nontuberculous Mycobacterial Lung Infection Caused by Mycobacterium Avium Complex | Phase 3 | Completed | 99 | KOR005 · KOR002 · KOR003 | 2020-12-22 – 2023-05-09 |
| [NCT01327625](https://clinicaltrials.gov/study/NCT01327625) | Efficacy Study of Azithromycin-based Therapy for Bronchiolitis Obliterans | N/A | Terminated | 6 | Asan Medical Center | 2011-03 – 2013-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 6건이 확인되었고 그중 6건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-azithromycin-1 -->

## 한국 시판 정보

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 200903777 | 비씨아지트로마이신정(수출용) | 흰색의 캡슐모양 필름코팅정제 | (주)비씨월드제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200903777/EE) | 유효 |
| 200201923 | 아지토멕스캅셀(수출용)(아지트로마이신)(수출명:AZITOMEXCaps) | 백색의 분말이 충진된 상하부 백색의 캅셀제 | (주)테라젠이텍스 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200201923/EE) | 취하 |
| 200003314 | 지로신캅셀(아지트로마이신)(수출용) | 백색의 분말이 든 상하 적갈색의 캅셀제이다. | 광동제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/200003314/EE) | 유효 |

위 표는 허가 최소 20건 중 3건입니다.

<!-- licenses:end -->

3건 모두 수출용 제품입니다.

<!-- review:begin kr-lf-20261225-azithromycin-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Azithromycin의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M250781]아지트로마이신수화물 | 17 |
| 주성분 (MFDS 원문) | [M222871]아지트로마이신 | 2 |
| 업체 | 한국화이자제약(주) | 3 |
| 업체 | 일동제약(주) | 3 |
| 업체 | (주)비씨월드제약 | 1 |
| 업체 | 광동제약(주) | 1 |
| 업체 | 코오롱제약(주) | 1 |
| 업체 | 그 밖에 10종 | 10 |
| 제형 구성 | 단일제 | 19 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-azithromycin-1 -->

## 안전성 고려사항

허가사항의 경고 및 금기 정보는 이번 데이터에 포함되지 않아 허가사항을 참조해야 합니다. 아래는 약물 지식 그래프에서 확인된 금기 관련 질환과 약물 상호작용입니다.

- **지식 그래프상 금기 관련 질환** (허가 문구가 아닌 그래프 연관 정보): QT 연장 증후군(선천성 포함), 토르사드 드 푸앵트, 간 질환, 담낭 질환, *Clostridium difficile* 대장염, 신생아 괴사성 장염, 중증 근무력증(성인 발병형 포함), 신경근 접합부 질환, 청력 장애 및 청각계 질환
- **약물 상호작용** (조회된 총 100건 중 일부):
  - **Major**: Cisapride, Dolasetron (QT 연장 위험과 관련된 병용)
  - **Moderate**: Famotidine, Loperamide, Clarithromycin, Levofloxacin, Granisetron, 알루미늄·마그네슘 함유 제산제, 완하제(Bisacodyl, Lactulose 등)
  - **Minor**: Amoxicillin, Metronidazole

## 결론 및 다음 단계

**결정: Hold**

**사유:**
고아밀라제혈증 예측은 모델 점수(0.9981)만 있고 임상시험과 문헌이 없으며(L5), 검사 소견이라는 질환 특성상 기전적 연결도 불분명합니다. 현 단계에서는 진행을 권장하지 않습니다.

**진행하려면 필요한 것:**
- 허가증 원문(MFDS 첨부문서)에서 적응증, 경고, 금기 정보 확보 (현재 안전성 검토 진행을 막는 차단 요소)
- DrugBank 등에서 작용 기전(MOA) 데이터 확보
- 고아밀라제혈증과 azithromycin 사이의 생물학적 연결에 대한 가설 정립 및 문헌 검색
- 대안 검토: 근거가 상대적으로 있는 단클론 감마글로불린병증(전임상 근거, L4) 또는 겸상적혈구병의 폐 합병증(철회된 시험만 존재, L4)을 연구 질문 후보로 고려할 수 있으나, 이 역시 임상 근거는 없는 상태입니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Zithromax (azithromycin dihydrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d24bacb-feff-4c6a-b8df-625e1435387a) |
| 2026-11-24 | 허가 건수: “Azithromycin은 마크로라이드계 항생제로, 한국에서 단일제 3건이 허가되어 시판…” → 자료 기준으로 수정(건수는 빠른 개요와 표) | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 6건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

