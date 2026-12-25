---
layout: default
title: Ketorolac
parent: 높은 근거 (L1-L2)
nav_order: 450
evidence_level: L1
indication_count: 3
last_modified_at: 2026-11-24
description: "Ketorolac: 예측 신규 적응증 두통 질환 (Headache Disorder) (근거 수준 L1). 기존 적응증: 1. 중등도 및 중증의 급성통증(수술후 통증 포함)에 대한 단기요법 2. 2세 이상의 소아 마약성 진통제가…"
monitor_inn: "ketorolac"
predicted_indications: ["headache disorder", "rosacea conjunctivitis", "trigeminal autonomic cephalalgia"]
---

# Ketorolac
{: .fs-9 }

근거 수준: **L1** | 예측 적응증: **3** 건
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

## 케토롤락(Ketorolac): 급성 통증에서 두통 질환으로
{: .text-alpha }

## 한 문장 요약

케토롤락은 비스테로이드성 소염진통제(NSAID)로, 한국에서 단기 통증 조절용 주사제와 정제 등으로 시판되고 있습니다. TxGNN 모델은 **두통 질환(Headache Disorder)**에 효과가 있을 수 있다고 예측하며, 현재 **18건의 임상시험**과 **19편의 문헌**이 이 방향을 지지합니다. 특히 편두통과 긴장성 두통에서 직접 검증한 시험과 체계적 문헌고찰이 있습니다.

## 빠른 개요

| 항목 | 내용 |
|------|------|
| 기존 적응증 | 1. 중등도 및 중증의 급성통증(수술후 통증 포함)에 대한 단기요법 2. 2세 이상의 소아 마약성 진통제가 금기인 중증의 수술 후 통증 ([MFDS 허가사항 PDF](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907963/EE)) |
| 예측 신규 적응증 | 두통 질환 (Headache Disorder) |
| TxGNN 예측 점수 | 0.9943 |
| 근거 수준 | L1 (아래 유의사항 참조) |
| 한국 시판 현황 | 시판 중 (유효 허가 최소 19건) |
| 허가증 수 | 최소 20건 |
| 권장 결정 | Proceed with Guardrails |

> **유의사항:** L1 판정은 완료된 Phase 3 시험(예: 소아 편두통에서 비강 vs 정맥 케토롤락 시험 NCT02358681)과 다수의 Phase 4 시험, 체계적 문헌고찰을 종합한 것입니다. 일부 시험은 케토롤락이 병용요법의 일부이거나 비교군이어서 케토롤락 단독 효과를 판단하기 어렵습니다.

## 이 예측이 타당한 이유는?

미국 FDA가 승인한 Ketorolac 처방 정보(Prescribing Information)의 “Clinical Pharmacology” 항목에 따르면(비공식 번역): “케토롤락 트로메타민은 동물 모델에서 진통 활성을 나타내는 비스테로이드성 소염진통제(NSAID)이다. 케토롤락의 작용기전은 다른 NSAID와 마찬가지로 완전히 밝혀지지 않았으나, 프로스타글란딘 합성효소 억제와 관련이 있을 수 있다.” 영어 원문: "Ketorolac tromethamine is a nonsteroidal anti-inflammatory drug (NSAID) that exhibits analgesic activity in animal models. The mechanism of action of ketorolac, like that of other NSAIDs, is not completely understood but may be related to prostaglandin synthetase inhibition." ([DailyMed: Toronova Ii Suik (ketorolac tromethamine) prescribing information, Advanced Rx of Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49dd153c-10e8-505b-e063-6394a90a595f), 버전 2026-11-13; 확인일 2026-11-19). 알려진 약리학에 따르면 케토롤락은 비선택적 COX-1/COX-2 억제제입니다. 프로스타글란딘 합성을 억제해 통증과 염증을 줄입니다.

편두통과 긴장성 두통의 통증에는 말초·중추 감작과 신경인성 염증이 관여합니다. 따라서 프로스타글란딘 합성을 억제하는 진통제는 급성 두통 치료에 기전상 직접 연결됩니다. TxGNN의 높은 예측 점수(0.994)도 이러한 임상 근거와 일치합니다.

## 임상시험 근거

두통 관련 시험 18건 중 관련성이 높은 10건입니다. 시험 결과 수치는 확보되지 않았고, 아래는 시험 설계와 목적입니다.

| 시험 번호 | 단계 | 상태 | 참여자 수 | 주요 발견 |
|---------|------|------|----------|---------|
| [NCT01807234](https://clinicaltrials.gov/study/NCT01807234) | Phase 4 | 완료 | 72 | 급성 편두통에서 케토롤락 비강 스프레이 vs 수마트립탄 비강 스프레이 vs 위약 비교 |
| [NCT00483717](https://clinicaltrials.gov/study/NCT00483717) | Phase 2 | 완료 | 173 | 급성 편두통에서 비강 케토롤락의 이중맹검 위약대조 안전성·진통 효과 평가 |
| [NCT02358681](https://clinicaltrials.gov/study/NCT02358681) | Phase 3 | 완료 | 59 | 소아 편두통에서 비강 vs 정맥 케토롤락의 비열등성 시험 |
| [NCT01011673](https://clinicaltrials.gov/study/NCT01011673) | Phase 4 | 완료 | 123 | 긴장성 두통에서 메토클로프라미드/디펜히드라민 vs 케토롤락 단독 비교 |
| [NCT01596166](https://clinicaltrials.gov/study/NCT01596166) | Phase 4 | 완료 | 56 | 응급실 소아 편두통에서 정맥 케토롤락과 메토클로프라미드 병용요법 평가 |
| [NCT01267864](https://clinicaltrials.gov/study/NCT01267864) | Phase 4 | 완료 | 330 | 급성 편두통에서 정맥 발프로산 vs 메토클로프라미드 vs 케토롤락 비교 |
| [NCT03221569](https://clinicaltrials.gov/study/NCT03221569) | Phase 4 | 불명 | 60 | 긴장성 두통에서 케타민 vs 케토롤락 비교 |
| [NCT06083571](https://clinicaltrials.gov/study/NCT06083571) | Phase 2 | 조기 종료 | 41 | 소아 응급실에서 비강 케토롤락 병용요법의 정맥 케토롤락 대비 비열등성 평가 |
| [NCT03081416](https://clinicaltrials.gov/study/NCT03081416) | Phase 3 | 완료 | 80 | 응급실 일차성 두통에서 비강 케타민 vs 표준치료 비교 (케토롤락의 역할은 요약문에서 불명확) |
| [NCT06729047](https://clinicaltrials.gov/study/NCT06729047) | Phase 1/2 | 모집 예정 | 330 | 척추마취 후 두통 예방에서 네오스티그민+아트로핀 vs 케토롤락 비교 |

## 문헌 근거

RCT를 우선하고 이어서 체계적 문헌고찰과 가이드라인 순으로 10편을 선정했습니다.

| PMID | 연도 | 유형 | 저널 | 주요 발견 |
|------|-----|------|------|---------|
| [35138658](https://pubmed.ncbi.nlm.nih.gov/35138658/) | 2022 | 체계적 문헌고찰/메타분석 | Acad Emerg Med | 급성 편두통에서 비경구 케토롤락의 효과 평가 |
| [23298250](https://pubmed.ncbi.nlm.nih.gov/23298250/) | 2013 | 체계적 문헌고찰 | Headache | 케토롤락을 위약 또는 다른 치료와 비교한 RCT를 검토했으며, 효과에 대한 근거가 상충한다고 보고 |
| [37849443](https://pubmed.ncbi.nlm.nih.gov/37849443/) | 2024 | 체계적 문헌고찰/메타분석 | Adv Clin Exp Med | 성인 편두통에서 정맥 케토롤락 vs 메토클로프라미드 비교 |
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | 가이드라인 | Headache | 응급실 성인 편두통 비경구 약물치료에 대한 미국두통학회 2025 가이드라인 개정 |
| [24433525](https://pubmed.ncbi.nlm.nih.gov/24433525/) | 2014 | 체계적 문헌고찰 | Headache | 삽화성 긴장성 두통의 비경구 치료 약제 검토 |
| [34822214](https://pubmed.ncbi.nlm.nih.gov/34822214/) | 2022 | RCT | Acad Emerg Med | 소아 편두통에서 비강 케토롤락의 정맥 케토롤락 대비 비열등성 검증 |
| [35670115](https://pubmed.ncbi.nlm.nih.gov/35670115/) | 2022 | RCT | Headache | 소아 편두통에서 메토클로프라미드 단독 vs 케토롤락 추가 병용 비교 |
| [30783794](https://pubmed.ncbi.nlm.nih.gov/30783794/) | 2019 | RCT | Neurol Sci | 편두통에서 덱사메타손, 메토클로프라미드, 케토롤락, 클로르프로마진의 통증 완화와 재발 방지 비교 |
| [41100185](https://pubmed.ncbi.nlm.nih.gov/41100185/) | 2025 | RCT | Cephalalgia | 응급실 급성 편두통에서 후두신경차단 병용의 효과 평가 |
| [1514724](https://pubmed.ncbi.nlm.nih.gov/1514724/) | 1992 | RCT | Ann Emerg Med | 급성 편두통에서 근주 케토롤락 vs 메페리딘+히드록시진 비교 |

<!-- review:begin kr-lt-20261225-ketorolac-1 -->

## 국내에 등록된 임상시험

이 표는 ClinicalTrials.gov에 등록된 중재적(interventional) 임상시험 가운데 Ketorolac을(를) 시험 중재로 명시하고 한국 내 시험기관이 한 곳 이상인 시험을 보여줍니다. 이 페이지의 「임상시험 근거」 항목과는 다릅니다. 그 항목은 모델이 예측한 적응증의 시험을 국가 구분 없이 다루고, 이 표는 이 약물이 한국에서 등록된 임상시험이 있는지에 답합니다. 시험 제목과 시험기관 이름은 등록 원문을 그대로 옮긴 것이며 번역하지 않았습니다. 임상시험 등록은 해당 적응증에 효과가 있다는 근거가 아니며, 이 페이지의 근거 수준이나 권고를 바꾸지 않습니다.

| 등록번호 | 시험 제목 | 임상시험 단계 | 상태 | 목표 대상자 수 | 국내 시험기관 | 기간 |
|------|------|------|------|------|------|------|
| [NCT01543165](https://clinicaltrials.gov/study/NCT01543165) | Efficacy of Nefopam and Morphine in Balanced Analgesia for Acute Ureteric Colic | Phase 4 | Unknown | 111 | Seoul National University Bundang Hospital | 2012-12 – 2013-12 |
| [NCT00901628](https://clinicaltrials.gov/study/NCT00901628) | Periarticular Multimodal Drug Injections in Total Knee Arthroplasty | Phase 4 | Completed | 101 | Joint Reconstruction Center, Seoul National University Bundang Hospital | 2008-04 – 2009-04 |
| [NCT02141139](https://clinicaltrials.gov/study/NCT02141139) | Perioperative Inflammation and Breast Cancer Outcome | Phase 3 | Unknown | 1568 | Samsung Medical Center | 2014-09 |
| [NCT01761071](https://clinicaltrials.gov/study/NCT01761071) | Time Serial Analysis on Preemptive Analgesia of Preoperative Topical Diclofenac and Ketorolac in Photorefractive Keratectomy(PRK) | Phase 3 | Completed | 94 | Departement of Ophthalmology, Yonsei University College of Medicine | 2012-01 – 2012-12 |
| [NCT02039427](https://clinicaltrials.gov/study/NCT02039427) | The Effect of Prophylactic Ketorolac on Sore Throat After Thyroid Surgery | N/A | Completed | 192 | Yeungnam University Hospital | 2014-01 – 2015-10 |
| [NCT05861791](https://clinicaltrials.gov/study/NCT05861791) | Comparison of Patient-controlled Analgesia Regimenfor Postoperative Pain in Patients Undergoing Total Knee Arthroplasty | N/A | Completed | 98 | ChungAng University Gwangmyeong Hospital | 2023-02-07 – 2024-07-12 |
| [NCT05489796](https://clinicaltrials.gov/study/NCT05489796) | Bellomic PCA in Laparoscopic Gynecologic Surgery | N/A | Completed | 72 | Seoul National Univ. Bundang Hospital | 2022-06-30 – 2022-08-31 |
| [NCT02476799](https://clinicaltrials.gov/study/NCT02476799) | Analgesic Effects of US Bilateral Rectus Sheath Block for Laparoscopic GY Surgery | N/A | Completed | 60 | Ewha Womans University Mokdong Hospital | 2014-11 – 2015-05 |
| [NCT01836406](https://clinicaltrials.gov/study/NCT01836406) | Effect of Ketorolac and Remote Ischemic Preconditioning on Renal Ischemia-reperfusion Injury in Patients Undergoing Partial Nephrectomy | N/A | Completed | 16 | Severance hospital | 2012-12 – 2013-06 |

출처: ClinicalTrials.gov (필터 AREA[LocationCountry]South Korea AND AREA[StudyType]INTERVENTIONAL). 9건이 확인되었고 그중 9건을 임상시험 단계와 목표 대상자 수 순으로 표에 실었습니다. 확인일 2026-12-25.

<!-- review:end kr-lt-20261225-ketorolac-1 -->

## 한국 시판 정보

주사제, 정제, 점안액이 있고 수출용 허가도 포함됩니다. 허가 적응증 본문은 허가증 PDF 링크로만 제공되어 표에 요약하지 못했으므로 원문을 확인해야 합니다. 아래는 주요 허가 5건입니다.

<!-- review:begin kr-lic-20261105-ketorolac-1 -->

> **검토 정정 (2026-11-05)**: 원래 문장: “한국에는 총 20건의 허가증이 있으며 모두 단일제이고 유효합니다. 주사제, 정제, 점안액이 있고 수출용 허가도 포함됩니다.” 삭제: 허가 건수나 상태가 성분 기준으로 다시 맞춘 2026-11-05 기준 식품의약품안전처(nedrug) 허가 자료와 맞지 않습니다. 근거: [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug).

<!-- review:end kr-lic-20261105-ketorolac-1 -->

<!-- licenses:begin -->

| 허가번호 | 제품명 | 성상 | 업체명 | 허가사항 | 상태 |
|------|------|------|------|------|------|
| 201907963 | 케롤주(케토롤락트로메타민염) | 연한 노란색의 투명한 액체가 든 갈색앰플 주사제 | (주)씨엠지제약 | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201907963/EE) | 취하 |
| 199700240 | 케로라주(케토롤락트로메타민염) | 엷은 황색의 투명한 액체가 충전된 갈색 앰플제 | 동광제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199700240/EE) | 유효 |
| 201500216 | 케톨민주(케토롤락트로메타민) | 엷은 황색의 투명한 액체가 든 갈색 앰플 주사제 | 이연제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201500216/EE) | 유효 |
| 201700525 | 케라신주(케토롤락트로메타민) | 엷은 황색의 투명한 액체가 든 갈색 앰플 주사제 | 삼진제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/201700525/EE) | 유효 |
| 199500043 | 케토라신정(케토롤락트로메타민) | 이 약은 원형의 흰색 필름코팅정제이다. | 동국제약(주) | [허가사항 문서](https://nedrug.mfds.go.kr/pbp/cmn/pdfDownload/199500043/EE) | 유효 |

위 표는 허가 최소 20건 중 5건입니다.

<!-- licenses:end -->

<!-- review:begin kr-lf-20261225-ketorolac-1 -->

## 국내 품목허가 사실 요약

이 표는 이 보고서에 쓴 식품의약품안전처 품목허가 자료에서 프로그램이 집계한 것입니다. Ketorolac의 자료에는 허가 20건이 있고, 그중 19건이 유효하며 1건은 취소·만료되었습니다. 표의 숫자는 유효한 허가만 센 것이고, 항목 열의 문구는 MFDS 원문을 그대로 옮긴 것입니다.

| 구분 | 항목 (MFDS 원문) | 유효 허가 건수 |
|------|------|------|
| 주성분 (MFDS 원문) | [M222885]케토롤락트로메타민염 | 10 |
| 주성분 (MFDS 원문) | [M084703]케토롤락트로메타민 | 9 |
| 업체 | 한국코러스(주) | 3 |
| 업체 | 아주약품(주) | 1 |
| 업체 | 동광제약(주) | 1 |
| 업체 | 이연제약(주) | 1 |
| 업체 | 삼진제약(주) | 1 |
| 업체 | 그 밖에 12종 | 12 |
| 제형 구성 | 단일제 | 19 |

출처: 식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료(이 보고서에 쓴 자료 기준), 유효 허가 19건을 대상으로 집계했습니다. 자료가 바뀌면 프로그램이 다시 집계합니다. 확인일 2026-12-25.

<!-- review:end kr-lf-20261225-ketorolac-1 -->

## 안전성 고려사항

허가사항의 경고·금기 본문은 이번 자료에서 확보하지 못했습니다. 안전성 정보는 허가사항을 참조하세요. 아래는 확보된 보조 정보입니다.

- **지식그래프 기반 금기 질환**(허가 문구가 아니라 TxGNN 지식그래프의 약물-질환 금기 연결 기준): 소화성 궤양(활동성 포함), 위궤양, 염증성 장질환, 고혈압, 심근경색·뇌졸중 등 심뇌혈관 질환, 신기능 장애, 간질환, 천식, 응고 장애·혈우병, 빈혈, 당뇨병 및 당뇨병성 케톤산증, 류마티스 관절염, 담낭 질환, 안구건조증
- **약물 상호작용**: 총 222건이 확인되었고, 아래는 데이터에 포함된 20건 중 수준별로 정리한 것입니다.
  - 주요(Major): 아세틸살리실산(아스피린)
  - 중등도(Moderate): 코르티코스테로이드(베타메타손, 부데소니드, 덱사메타손, 히드로코르티손), 설포닐우레아계 혈당강하제(클로르프로파미드, 글리메피리드, 글리피지드, 글리부라이드 등), 카나마이신, 레보플록사신, 발살라자이드 등
  - 경미(Minor): 파모티딘, 라니티딘, 시메티딘, 리나클로타이드
- **운용상 주의**: 허가상 투여 기간 제한(5일), 고령자와 신장애 환자의 용량 감량, 항응고제·다른 NSAID·리튬과의 병용 주의가 필요합니다. 문헌에는 케토롤락 병용 시 리튬 독성이 나타난 증례 보고(PMID 7928331)가 있습니다.

## 결론 및 다음 단계

**결정: Proceed with Guardrails**

**사유:**
편두통과 긴장성 두통에서 케토롤락을 직접 시험한 다수의 완료된 Phase 3/4 시험, 체계적 문헌고찰, 가이드라인이 있어 근거 수준은 L1입니다. 다만 NSAID 계열 위험(위장관 출혈, 신손상, 심혈관 사건, 출혈)과 많은 약물 상호작용 때문에 안전장치가 필요합니다.

**진행하려면 필요한 것:**
- 허가사항(경고·금기·적응증) 원문 확인 및 정리
- 상세한 약물 작용 기전(MOA) 데이터 보완
- 투여 기간 제한(5일), 고령자·신장애 환자 감량 기준, 고위험 병용약물 점검 기준 설정
- 단독요법 효과와 병용요법 효과를 구분할 수 있는 근거 보완
- 시험 결과 수치와 메타분석 결과를 포함한 상세 검토

**참고:** 같은 약물의 다른 예측 적응증 중 "주사비 결막염"(TxGNN 0.9940)은 시험과 문헌이 없어 Hold, "삼차신경 자율신경성 두통"(0.9939)은 간접 근거만 있어 추가 연구가 필요한 질문 수준입니다.

<!-- review:begin log -->

## 검토 기록

이 페이지의 검토 기록입니다. 식품의약품안전처 의약품안전나라(nedrug) 허가 자료와 대조했습니다. 정정은 기본적인 사실 진술에 한정되며, 모델 예측·근거 수준·결론은 고쳐 쓰지 않았습니다. 작용 기전 자료가 없다는 문장은 인용한 공식 처방 정보 또는 데이터베이스의 발췌문(비공식 번역 포함)으로 교체했습니다.

| 검토일 | 항목 | 처리 | 근거 |
|------|------|------|------|
| 2026-11-05 | 삭제: “한국에는 총 20건의 허가증이 있으며 모두 단일제이고 유효합니다” | 정정 | [식품의약품안전처 의약품안전나라(nedrug) 의약품 허가 정보](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-11-19 | “작용 기전 데이터가 없습니다” 문장을 미국 처방 정보 발췌문으로 교체 | 작용 기전 자료가 없다는 문장을 출처가 있는 발췌문으로 교체 | [DailyMed: Toronova Ii Suik (ketorolac tromethamine) prescribing information, Advanced Rx of Tennessee, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49dd153c-10e8-505b-e063-6394a90a595f) |
| 2026-12-25 | 한국 품목허가 사실 요약 (유효 허가 19건 기준) | 출처가 있는 단락 추가 | [식품의약품안전처 의약품안전나라(nedrug) 품목허가 자료](https://nedrug.mfds.go.kr/searchDrug) |
| 2026-12-25 | 한국에 등록된 임상시험 9건 (ClinicalTrials.gov에서 시험기관 소재 국가로 선별) | 출처가 있는 단락 추가 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 면책 조항

본 콘텐츠는 연구 목적으로만 제공되며 의학적 조언을 구성하지 않습니다.
임상 적용 전에 임상적 검증이 필요합니다.

---

