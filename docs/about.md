---
layout: default
title: 소개
nav_order: 90
permalink: /about/
description: "KrTxGNN은 藥提醒科技有限公司 (yao.care)가 Harvard TxGNN 모델을 기반으로 개발한 약물재창출 예측 플랫폼으로, 대한민국 MFDS 허가 의약품을 대상으로 합니다."
---

# 소개

<div class="key-takeaway">
AI로 약물재창출 근거 검증을 가속화합니다 — 예측부터 근거까지 한눈에.
</div>

---

<!-- local-facts:start（母目錄 .claude/gen_local_pages_20261119.py 產生，勿手改）-->
## 대한민국: 숫자로 보는 이 사이트의 데이터

국내 데이터: [의약품안전나라(nedrug) 의약품 검색](https://nedrug.mfds.go.kr/searchDrug). 국내 데이터는 식품의약품안전처 의약품안전나라(nedrug)의 의약품 허가 자료입니다. 취소·취하된 품목은 정상 품목으로 세지 않습니다.

| 항목 | 값 |
|---|---|
| 보고서가 공개된 의약품 | {{ site.data.local_facts.drugs_total }} |
| 국내 데이터에 있는 의약품 | {{ site.data.local_facts.licence.drugs_with_data }} |
| …정상 품목이 1건 이상 | {{ site.data.local_facts.licence.drugs_with_current }} |
| …품목은 있으나 정상 품목 없음 | {{ site.data.local_facts.licence.drugs_none_current }} |
| 국내 데이터에 없는 의약품 | {{ site.data.local_facts.licence.drugs_without_data }} |
| 국내 품목 수(의약품 허가 품목) | {{ site.data.local_facts.licence.items_total }} |
| …그중 정상 | {{ site.data.local_facts.licence.items_current }} |
| 검토 기록 항목 | {{ site.data.local_facts.reviews.records }} |
| 검토 기록이 있는 의약품 페이지 | {{ site.data.local_facts.reviews.public_pages_with_records }} |
| 다른 TxGNN 사이트에 없는 예측 약물–질환 쌍 | {{ site.data.local_facts.cross.unique_pairs }} |

{% if site.data.local_facts.top_licensed.size > 0 %}정상 의약품 허가 품목이 가장 많은 의약품: {% for r in site.data.local_facts.top_licensed %}[{{ r.t }}]({{ r.u | relative_url }}) ({{ r.lv }}){% unless forloop.last %}, {% endunless %}{% endfor %}{% endif %}

{% if site.data.local_facts.recent_reviews.size > 0 %}검토 기록의 최근 정정: {% for r in site.data.local_facts.recent_reviews limit: 8 %}[{{ r.t }}]({{ r.u | relative_url }}) ({{ r.d }}): {{ r.s }}{% unless forloop.last %}; {% endunless %}{% endfor %}{% endif %}

같은 의약품에 대해 다른 TxGNN 사이트에 없는 예측의 예: [Propacetamol]({{ '/drugs/propacetamol/' | relative_url }}) → migraine disorder, [Pranlukast]({{ '/drugs/pranlukast/' | relative_url }}) → bronchitis, [Alpha-Tocopherol]({{ '/drugs/alpha-tocopherol/' | relative_url }}) → 약물 유발 골다공증, [Anagliptin]({{ '/drugs/anagliptin/' | relative_url }}) → opsismodysplasia, [Arformoterol Tartrate]({{ '/drugs/arformoterol-tartrate/' | relative_url }}) → 과투명 폐, [Camostat Mesylate]({{ '/drugs/camostat-mesylate/' | relative_url }}) → 무산증, [Cefamandole Nafate]({{ '/drugs/cefamandole-nafate/' | relative_url }}) → 혈색소병증, [Cefmetazole Sodium]({{ '/drugs/cefmetazole-sodium/' | relative_url }}) → 다클론성 과점도 증후군.

<!-- local-facts:end -->

## 배경

<p class="key-answer" data-question="KrTxGNN이란 무엇입니까?">
<strong>KrTxGNN</strong>은 Harvard 대학교 Zitnik Lab이 <em>Nature Medicine</em>에 발표한 TxGNN
모델을 기반으로 구축한 약물재창출 연구 지원 플랫폼입니다. 대한민국 MFDS가 허가한 의약품의
적응증 확대를 예측합니다. AI 예측 점수뿐만 아니라 ClinicalTrials.gov와 PubMed의 임상 근거를
통합하여, 연구자가 각 예측의 임상 근거 수준을 신속하게 확인할 수 있도록 합니다.
</p>

<a href="{{ '/drugs/' | relative_url }}">전체 의약품 보고서</a>, <a href="{{ '/methodology/' | relative_url }}">방법론</a>,
<a href="{{ '/guide/' | relative_url }}">사용 안내</a>, <a href="{{ '/sources/' | relative_url }}">데이터 출처</a>,
<a href="{{ '/downloads/' | relative_url }}">다운로드</a> 페이지에서 근거 등급별 보고서와 원본 데이터를 확인할 수 있습니다.
근거 등급별로는 <a href="{{ '/evidence-high/' | relative_url }}">높음</a>, <a href="{{ '/evidence-medium/' | relative_url }}">중등도</a>,
<a href="{{ '/evidence-low/' | relative_url }}">모델 예측만</a> 페이지에서 바로 살펴볼 수 있습니다.

---

## 개발사 소개

본 플랫폼은 **藥提醒科技有限公司** (yao.care, 사업자등록번호 83620786, 12F, No. 220, Sec. 2,
Taiwan Blvd., West Dist., Taichung City, Taiwan)가 개발하고 운영합니다.

KrTxGNN은 이 회사의 "TxGNN 약물재창출" 제품군 중 대한민국 사이트입니다.
동일한 시스템이 30개 국가 및 지역에 배포되어 있으며, 각각 `{CC}TxGNN`
(JpTxGNN, UsTxGNN, DETxGNN 등)으로 명명되어 `{cc}txgnn.yao.care`에서 운영됩니다.
제품 개요: <https://www.yao.care/medical/txgnn/>.

TxGNN 모델 자체는 Harvard Medical School의 Zitnik Lab이 개발하여 *Nature Medicine*에
발표했습니다. 본 플랫폼은 藥提醒科技有限公司가 해당 모델을 기반으로 구축한 운영 시스템으로,
국가별 의약품 허가 데이터 통합, 지식 그래프에 이미 기록된 용도를 제외한 딥러닝 예측, PubMed / ClinicalTrials
근거 등급화, SMART on FHIR 전자의무기록 연동을 포함합니다.

---

## 약물재창출이란?

<p class="key-answer" data-question="약물재창출이란 무엇입니까?">
<strong>약물재창출</strong>이란 기존 의약품에서 새로운 치료 용도를 찾는 것을 말합니다.
신약을 처음부터 개발하는 경우 10~15년과 10억&ndash;20억 미국 달러가 소요되는 데 비해,
약물재창출은 3~5년과 1억&ndash;3억 미국 달러가 소요되며 사람에 대한 안전성 데이터가 이미
존재하므로 실패 위험이 낮습니다.
</p>

<table class="comparison-table">
<thead>
<tr><th>항목</th><th>신약 개발</th><th>약물재창출</th></tr>
</thead>
<tbody>
<tr><td>기간</td><td>10&ndash;15년</td><td>3&ndash;5년</td></tr>
<tr><td>비용</td><td>10억&ndash;20억 미국 달러</td><td>1억&ndash;3억 미국 달러</td></tr>
<tr><td>안전성 데이터</td><td>새로 확보해야 함</td><td>사람 데이터가 이미 존재</td></tr>
<tr><td>실패 위험</td><td>매우 높음 (&gt;90%)</td><td>비교적 낮음</td></tr>
</tbody>
</table>

---

## TxGNN이란?

<p class="key-answer" data-question="TxGNN이란 무엇입니까?">
<a href="https://www.nature.com/articles/s41591-024-03233-x">TxGNN</a>은 Harvard Medical School의
Zitnik Lab이 개발하여 <em>Nature Medicine</em>에 발표한 딥러닝 모델입니다.
새로운 약물&ndash;질병 연관성을 예측하며, 임상의를 위해 특별히 설계된 최초의 약물재창출
파운데이션 모델입니다.
</p>

<blockquote class="expert-quote">
"TxGNN은 17,080개 질환을 포괄하는 지식 그래프를 통합하고 그래프 신경망을 사용하여
노드 간의 복잡한 관계를 학습함으로써, 희귀질환에 대한 약물의 잠재적 효능을 예측합니다."
<cite>&mdash; Huang et al., Nature Medicine (2024)</cite>
</blockquote>

---

## 근거 수준(L1~L5)이란?

<p class="key-answer" data-question="약물재창출 보고서에서 근거 수준 L1부터 L5까지는 어떻게 나뉘나요?">
KrTxGNN의 각 예측-질병 조합에는 <strong>근거 수준(L1~L5)</strong>이 함께 표시됩니다. 이는 ClinicalTrials.gov와 PubMed에서 확인되는 임상 근거가 해당 예측을 얼마나 직접적으로 지지하는지에 따라 여러 단계로 나눈 것으로, 등급이 높을수록 임상시험이나 논문 등 직접적인 근거가 더 많다는 뜻이고, 등급이 낮을수록 TxGNN 모델의 지식 그래프 추론 비중이 커진다는 뜻입니다. 각 단계의 정확한 판정 기준은 <a href="{{ '/methodology/' | relative_url }}">방법론</a> 페이지에 공개되어 있습니다.
</p>

---

## 데이터 출처

예측, 근거, 의약품 데이터의 출처와 각 라이선스 및 갱신 주기는
<a href="{{ '/sources/' | relative_url }}">데이터 출처</a> 페이지에 정리되어 있습니다.

---

## 학술적 근거

> Huang, K., et al. (2024). A foundation model for clinician-centered drug repurposing. *Nature Medicine*.
> [DOI: 10.1038/s41591-024-03233-x](https://doi.org/10.1038/s41591-024-03233-x)

---

## 규모

| 항목 | 값 |
|------|-------|
| 의약품 보고서 | {{ site.data.drug_stats.total_drugs }} |
| 규제 기관 | MFDS |
| 배포 사이트 | 30개 국가 / 지역 |

---

## 연락처

- **GitHub Issues**: <https://github.com/yao-care/KrTxGNN/issues>
- **개발사**: 藥提醒科技有限公司 (<https://www.yao.care>, service@yao.care)
- **제품 개요**: <https://www.yao.care/medical/txgnn/>
- **개인정보 처리방침**: <a href="{{ '/privacy-policy/' | relative_url }}">개인정보 처리방침</a> (본 사이트는 정적 사이트이며, 이용 통계를 위해 Google Analytics 4 분석 쿠키를 사용합니다)

---

<div class="disclaimer">
<strong>면책 조항</strong><br>
본 보고서는 학술 연구 참고용으로만 제공되며 <strong>의료 조언을 구성하지 않습니다</strong>. 반드시 담당 의사의 지시를 따르시고, 임의로 약물을 조정하지 마십시오. 모든 약물재창출 결정은 완전한 임상 검증과 규제 당국의 심사를 거쳐야 합니다.
<br><br>
<small>검토: 藥提醒科技有限公司 (yao.care)</small>
</div>
