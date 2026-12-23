---
permalink: /
title: ""
excerpt: ""
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

{% if site.google_scholar_stats_use_cdn %}
{% assign gsDataBaseUrl = "https://cdn.jsdelivr.net/gh/" | append: site.repository | append: "@" %}
{% else %}
{% assign gsDataBaseUrl = "https://raw.githubusercontent.com/" | append: site.repository | append: "/" %}
{% endif %}
{% assign url = gsDataBaseUrl | append: "google-scholar-stats/gs_data_shieldsio.json" %}

<span class='anchor' id='about-me'></span>


I am currently a fourth-year Ph.D. student at the School of Computer Science and Technology, Dalian University of Technology, supervised by [Prof. Hongfei Lin](https://scholar.google.com/citations?hl=zh-CN&user=kV68br0AAAAJ). 
My research interests lie in natural language processing, text mining, and AI security. 
I am particularly interested in detecting hate speech and hateful memes prevalent on social platforms by developing novel deep learning methods, specifically large language models, for semantic analysis.
I also have a fortunate opportunity to work with [Prof. Roy Ka-Wei Lee](https://scholar.google.com/citations?user=uQxdOlsAAAAJ) at the University of British Columbia.

If you are interested in my work, please contact me via [dut_ljy@foxmail.com](dut_ljy@foxmail.com).


<!-- # 🔥 News

<div style="max-height: 150px; overflow-y: auto; padding-right: 12px;" markdown="1">

- *2026.12*: &nbsp;🎉 Our survey on Chinese toxic content detection and safeguarding was accepted by TAFFC!
- *2026.11*: &nbsp;🎉 Our two papers were accepted by AAAI 2027!
- *2026.10*: &nbsp;🎉 I am honored to receive the Qu Bochuan Scholarship, the highest student honor at Dalian University of Technology!
- *2026.09*: &nbsp;🎉 I am honored to receive the National Scholarship for Graduate Students!
- *2026.08*: &nbsp;🎉 I am honored to receive the Outstanding Student Award from the Tencent Rhino-Bird Elite Talent Program (only 10 recipients nationwide)!
- *2026.04*: &nbsp;🎉 One of our papers was accepted by ACL 2026 (Industry Track)!
- *2026.04*: &nbsp;🎉 One of our papers was accepted by SIGIR 2026!

</div> -->

# 🚀 Projects

<style>
.project-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 18px;
  margin: 12px 0 22px;
}
@media (max-width: 720px) {
  .project-grid { grid-template-columns: 1fr; }
}
.project-card {
  display: block;
  border: 1px solid #e3e7ee;
  border-radius: 6px;
  overflow: hidden;
  background: #fff;
  text-decoration: none;
  color: inherit;
  transition: transform .15s ease, box-shadow .15s ease, border-color .15s ease;
}
.project-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 14px rgba(0, 54, 159, 0.10);
  border-color: #00369F;
}
.project-card .cover {
  width: 100%;
  aspect-ratio: 4 / 3;
  object-fit: cover;
  display: block;
  background: #f4f7fc;
}
.project-card .body {
  padding: 10px 12px 12px;
}
.project-card .title {
  font-weight: 600;
  font-size: 0.96rem;
  color: #00369F;
  margin: 0 0 4px;
}
.project-card .desc {
  font-size: 0.82rem;
  color: #525c6b;
  line-height: 1.45;
  margin: 0;
}
.project-card.placeholder {
  border-style: dashed;
  background: #f7f9fc;
  cursor: default;
  pointer-events: none;
}
.project-card.placeholder .cover {
  display: flex; align-items: center; justify-content: center;
  color: #8a93a3; font-style: italic; font-size: 0.9rem;
}
</style>

<div class="project-grid">

  <a class="project-card" href="https://dut-lujunyu.github.io/ToxiCN-Family/" target="_blank">
    <img class="cover" src="images/projects/toxicn-family.png" alt="ToxiCN-Family">
    <div class="body">
      <p class="title">ToxiCN-Family</p>
      <p class="desc">Chinese toxic language benchmarks — text &amp; multimodal (ToxiCN, ToxiCN_MM).</p>
    </div>
  </a>

  <!-- CITA -->
  <a class="project-card" href="https://huggingface.co/datasets/kk04jy/CITA" target="_blank">
    <img class="cover" src="images/projects/cita.png" alt="CITA">
    <div class="body">
      <p class="title">CITA</p>
      <p class="desc">Red-teaming, benchmarking, and defense for implicit Chinese toxic language detection.</p>
    </div>
  </a>

</div>

# 📝 Publications

<!-- for example -->
<!-- - <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">ACL 2024</span><span style="color:red">(Oral)</span> [GenTranslate: Large Language Models are Generative Multilingual Speech and Machine Translators](https://aclanthology.org/2024.acl-long.5.pdf), **<u>Yuchen Hu</u>**, Chen Chen, Chao-Han Huck Yang, Ruizhe Li, Dong Zhang, Zhehuai Chen, Eng Siong Chng. [[Code]](https://github.com/YUCHEN005/GenTranslate) [[Data]](https://huggingface.co/datasets/PeacefulData/HypoTranslate) -->

## Main Publications
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">TAFFC 2027</span> [Detection and Safeguarding of Chinese Toxic Content from Users and LLMs: A Survey](https://ieeexplore.ieee.org/document/11854428), <span style="color: #00369F;">**Junyu Lu**</span>, Weiming Wang, Deyi Ji, Lanyun Zhu, Roy Ka-Wei Lee, Bo Xu, Liang Yang, Hongfei Lin.
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">AAAI 2027</span> [CITA: A Chinese Implicit Toxicity Attack Benchmark via Implicit Enhancement and Obfuscation Rewriting](https://arxiv.org/abs/2605.22258), Jingyi Kang<sup>†</sup>, <span style="color: #00369F;">**Junyu Lu**</span><sup>†</sup> (Project Leader), Bo Xu, Hongbo Wang, Siyuan Li, Linlin Zong, Roy Ka-Wei Lee, Hongfei Lin. [[Repo]](https://huggingface.co/datasets/kk04jy/CITA)
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">AAAI 2027</span> [CIBuzzBench: A Benchmark for Cross-Lingual Understanding of Chinese Internet Buzzwords](https://arxiv.org/abs/2609.21722), Yifan Wang<sup>†</sup>, <span style="color: #00369F;">**Junyu Lu**</span><sup>†</sup>, Qifan Wang, Shun Zhang, Chaozhuo Li, Jiahao Liu, Zhijun Cao, Lingbin Bu, Fanliang Bu. [[Repo]](https://github.com/SuperYFan/CIBuzzBench)
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">SIGIR 2026</span> [Decoding Multimodal Cues: Unveiling the Implicit Meaning Behind Hateful Videos](https://dl.acm.org/doi/abs/10.1145/3805712.3809637), <span style="color: #00369F;">**Junyu Lu**</span>, Deyi Ji, Liqun Liu, Xiaokun Zhang, Youlin Wu, Roy Ka-Wei Lee, Peng Shu, Huan Yu, Jie Jiang, Bo Xu, Liang Yang, Hongfei Lin. [[Repo]](https://github.com/DUT-lujunyu/IARE)
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">SIGIR 2025</span> [Is Having Rationales Enough? Rethinking Knowledge Enhancement for Multimodal Hateful Meme Detection](https://dl.acm.org/doi/abs/10.1145/3726302.3730014), <span style="color: #00369F;">**Junyu Lu**</span>, Bo Xu, Xiaokun Zhang, Haohao Zhu, Kaichun Wang, Liang Yang, Hongfei Lin.
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">ACL 2025 findings</span> [Is LLM an Overconfident Judge? Unveiling the Capabilities of LLMs in Detecting Offensive Language with Annotation Disagreement](https://arxiv.org/abs/2502.06207), <span style="color: #00369F;">**Junyu Lu**</span>, Kai Ma, Kaichun Wang, Kelaiti Xiao, Roy Ka-Wei Lee, Bo Xu, Liang Yang, Hongfei Lin. [[Repo]](https://github.com/DUT-lujunyu/Disagreement) <a class="selected-scholar-citation" data-paper="acl2025-findings" href="https://scholar.google.com/citations?user=mMaIn0QAAAAJ" target="_blank" rel="noopener noreferrer" hidden></a>
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">NeurIPS 2024</span> [Towards Comprehensive Detection of Chinese Harmful Memes](https://arxiv.org/abs/2410.02378), <span style="color: #00369F;">**Junyu Lu**</span>, Bo Xu, Xiaokun Zhang, Hongbo Wang, Haohao Zhu, Dongyu Zhang, Liang Yang, Hongfei Lin. [[Repo]](https://github.com/DUT-lujunyu/ToxiCN_MM) <a class="selected-scholar-citation" data-paper="neurips2024" href="https://scholar.google.com/citations?user=mMaIn0QAAAAJ" target="_blank" rel="noopener noreferrer" hidden></a>
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">COLING 2024</span> [Take its Essence, Discard its Dross! Debiasing for Toxic Language Detection via Counterfactual Causal Effect](https://aclanthology.org/2024.lrec-main.1353/), <span style="color: #00369F;">**Junyu Lu**</span>, Bo Xu, Xiaokun Zhang, Kaiyuan Liu, Dongyu Zhang, Liang Yang, Hongfei Lin. [[Repo]](https://github.com/DUT-lujunyu/Debias)
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">ACL 2023</span> [Facilitating Fine-grained Detection of Chinese Toxic Language: Hierarchical Taxonomy, Resources, and Benchmarks](https://aclanthology.org/2023.acl-long.898.pdf), <span style="color: #00369F;">**Junyu Lu**</span>, Bo Xu, Xiaokun Zhang, Changrong Min, Liang Yang, Hongfei Lin. [[Repo]](https://github.com/DUT-lujunyu/ToxiCN) <a class="selected-scholar-citation" data-paper="acl2023" href="https://scholar.google.com/citations?user=mMaIn0QAAAAJ" target="_blank" rel="noopener noreferrer" hidden></a>
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">TASLP 2023</span> [Hate Speech Detection via Dual Contrastive Learning](https://ieeexplore.ieee.org/abstract/document/10180106), <span style="color: #00369F;">**Junyu Lu**</span>, Hongfei Lin, Xiaokun Zhang, Zhaoqing Li, Tongyue Zhang, Linlin Zong, Fenglong Ma, Bo Xu. <a class="selected-scholar-citation" data-paper="taslp2023" href="https://scholar.google.com/citations?user=mMaIn0QAAAAJ" target="_blank" rel="noopener noreferrer" hidden></a>
<!-- - <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">NLPCC 2022</span> [Multi-task Hierarchical Cross-Attention Network for Multi-label Text Classification](https://link.springer.com/chapter/10.1007/978-3-031-17189-5_13), <span style="color: #00369F;">**Junyu Lu**</span><sup>†</sup>, Hao Zhang<sup>†</sup>, Zhexu Shen, Kaiyuan Shi, Liang Yang, Bo Xu, Shaowu Zhang, Hongfei Lin. [[Repo]](https://github.com/DUT-lujunyu/MHCAN) -->

<style>
.selected-scholar-citation {
  display: inline-block;
  margin-left: 5px;
  padding: 1px 8px;
  background-color: #FEF3C7;
  color: #92400E !important;
  border: none;
  border-radius: 3px;
  font-size: 13px;
  font-weight: 600;
  line-height: 1.5;
  text-decoration: none !important;
  white-space: nowrap;
  vertical-align: baseline;
}

.selected-scholar-citation:hover {
  background-color: #FDE68A;
}

.selected-scholar-citation[hidden] {
  display: none !important;
}
</style>

<script defer src="{{ '/assets/js/selected-scholar-citations.js' | relative_url }}" data-repository="{{ site.repository | default: 'DUT-lujunyu/dut-lujunyu.github.io' }}"></script>

## Other Publications
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">ACL 2026</span> [ARGUS: Policy-Adaptive Ad Governance via Evolving Reinforcement with Adversarial Umpiring](https://aclanthology.org/2026.acl-industry.8/), Deyi Ji, <span style="color: #00369F;">**Junyu Lu**, Xuanyi Liu, Liqun Liu, Hailong Zhang, Peng Shu, Huan Yu, Jie Jiang, Tianrun Chen, Lanyun Zhu.
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">AAAI 2026</span> [Multi-Agent VLMs Guided Self-Training with PNU Loss for Low-Resource Offensive Content Detection](https://ojs.aaai.org/index.php/AAAI/article/view/41288), Han Wang, Deyi Ji, <span style="color: #00369F;">**Junyu Lu**</span>, Lanyun Zhu, Hailong Zhang, Haiyang Wu, Liqun Liu, Peng Shu, Roy Ka-Wei Lee. [[Repo]](https://github.com/Social-AI-Studio/MA-VLM)
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">ACL 2025 findings</span> [STATE ToxiCN: A Benchmark for Span-level Target-Aware Toxicity Extraction in Chinese Hate Speech Detection](https://arxiv.org/html/2501.15451v2), Zewen Bai, Shengdi Yin, <span style="color: #00369F;">**Junyu Lu**</span>, Jingjie Zeng, Haohao Zhu, Yuanyuan Sun, Liang Yang, Hongfei Lin. [[Repo]](https://github.com/shenmeyemeifashengguo/STATE-ToxiCN)
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">NAACL 2025</span> [Commonality and Individuality! Integrating Humor Commonality with Speaker Individuality for Humor Recognition](https://aclanthology.org/2025.naacl-long.385/), Haohao Zhu, <span style="color: #00369F;">**Junyu Lu**</span>, Xiaokun Zhang, Zeyuan Zeng, Zewen Bai, Liang Yang, Hongfei Lin.
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">ICASSP 2025</span> [Towards Patronizing and Condescending Language in Chinese Videos: A Multimodal Dataset and Detector](https://arxiv.org/abs/2409.05005), Hongbo Wang, <span style="color: #00369F;">**Junyu Lu**</span>, Yan Han, Kai Ma, Liang Yang, Hongfei Lin. [[Repo]](https://github.com/dut-laowang/PCLMM)
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">EMNLP 2024 findings</span> [PclGPT: A Large Language Model for Patronizing and Condescending Language Detection](https://arxiv.org/abs/2409.05005), Hongbo Wang, Mingda Li, <span style="color: #00369F;">**Junyu Lu**</span>, Hebin Xia, Liang Yang, Bo Xu, Ruizhu Liu, Hongfei Lin. [[Repo]](https://github.com/dut-laowang/emnlp24-PclGPT)
- <span style="display:inline-block; background-color:#00369F; color:#fff; padding:0px 7px; margin-right:5px; font-size:13px;">BIBM 2024</span> [CFAH: A Chinese Dataset for Detecting False Advertising in Healthcare](https://arxiv.org/abs/2409.05005), Weiru Fu, <span style="color: #00369F;">**Junyu Lu**</span>, Youlin Wu, Guangtao Xu, Liang Yang, Hongfei Lin, Jian Wang. [[Repo]](https://github.com/FuWeiru/CFAH)


**Note**: <sup>†</sup> denotes equal contribution. The full list of publications is in [Google Scholar](https://scholar.google.com/citations?user=mMaIn0QAAAAJ&hl=zh-CN).

# 📖 Educations
- *2023.09 - now*, Ph.D. student, School of Computer Science and Technology, [Dalian University of Technology](https://www.dlut.edu.cn).
- *2021.09 - 2023.06*, M.Sc. candidate, School of Computer Science and Technology, [Dalian University of Technology](https://www.dlut.edu.cn).
- *2017.09 - 2021.06*, B.Sc, School of Computer Science and Technology, [Dalian University of Technology](https://www.dlut.edu.cn).


# 💻 Internships
- *2025.05 - Now*, [Tencent Hunyuan](https://www.tencent.com/), Beijing, China. Supervisor: Dr. [Deyi Ji](https://scholar.google.com/citations?hl=zh-CN&user=r9-7am4AAAAJ)
- *2022.07 - 2022.12*, [China Mobile Research Institution](http://cmri.chinamobile.com/), Beijing, China. Supervisor: Dr. [Xue Han](https://scholar.google.com/citations?hl=zh-CN&user=Rg4xqCgAAAAJ)


# 🧑‍🔬 Services
## Organizer  
- [CCL25-Eval Task 10: Fine-grained Chinese Hate Speech Detection Evaluation.](https://tianchi.aliyun.com/competition/entrance/532298)
 
## Reviewer
- Conference PC Member: NeurIPS, WWW, SIGIR, ACL ARR, COLING, BIBM, ICASSP, 
- Journal Reviewer: TASLP, TKDD, TALLIP, ESWA, KBS


# 💬 Invited Talks
- *2024.11*, NeurIPS2024 Pre-Presentation Meeting. AI Time. [[news](https://mp.weixin.qq.com/s/pI64JxiMY_B1gQYp9h2jPw)][[video](https://www.bilibili.com/video/BV19hUUYdE2k)]
- *2024.11*, **Academic Forum for Doctoral Students in 2024**. School of Computer Science and Technology, Dalian University of Technology. [[news](https://mp.weixin.qq.com/s/b_Pa7PUG_dxToUaF3EbgAQ)]


# 🎖 Honors and Awards
## Technique Evaluation
- 2026.07, AACL2026 PlurVA-LLM Workshop Task: Pluralistic Value Alignment Across China, Indonesia, and Sri Lanka, _Asia-Pacific Chapter of the Association for Computational Linguistics_, **The 2nd Place** in 20+ Teams. [[task](https://plurvallm2026.github.io/shared-task.html)] [[report](https://aclanthology.org/2026.plurvallm-1.7)]
- 2024.07, CCAC2024 Task1 Track1: Few-shot User Query Security Detection, _Chinese Information Processing Society of China_, **The 2nd Place** in 30+ Teams. [[task](https://github.com/rangwang/CCAC2024-FS_Moderation)]
- 2024.07, CCAC2024 Task1 Track2: Few-shot User Model Response Detection, _Chinese Information Processing Society of China_, **The 1st Place** in 30+ Teams. [[task](https://github.com/rangwang/CCAC2024-FS_Moderation)]
- 2022.05, NLPCC2022 Task5 Track1: Multi-label Classification Model for English Scientific Literature, _China Computer Federation_, **The 2nd Place** in 40+ Teams. [[task](http://tcci.ccf.org.cn/conference/2022/dldoc/NLPCC2022.SharedTask5.Guideline.pdf)] [[report](https://link.springer.com/chapter/10.1007/978-3-031-17189-5_13)]
- 2020.09, CCF-BDCI2020: E-commerce User Purchasing Behavior Prediction, _China Computer Federation_, **The 5th Place** in 120+ Teams. [[task](https://www.datafountain.cn/competitions/448)]

## Other Awards
- Doctoral Student Special Program of the Youth Scientific and Technological Talent Cultivation Project. China Association for Science and Technology (CAST). *2025*.
- Tencent Rhino-Bird Elite Talent Program & Outstanding Student Award. Tencent. *2026*.
- National Scholarship. The Ministry of Education of the People's Republic of China. *2023, 2025, 2026*.
- Huawei Scholarship. Huawei Technologies Co., Ltd. & Dalian University of Technology. *2022*.
- First Prize Scholarship for Postgraduate. Dalian University of Technology. *2022-2025*.

# Visitors
<!-- <script type="text/javascript" id="clustrmaps" src="//cdn.clustrmaps.com/map_v2.js?cl=ffffff&w=a&t=n&d=0ZVhiD0S7RJSzhyvpjJf3J71bQ62KTj9lerWE1VBMsY"></script> -->

<script type="text/javascript" id="clustrmaps" src="//cdn.clustrmaps.com/map_v2.js?cl=ffffff&w=500&t=n&d=0ZVhiD0S7RJSzhyvpjJf3J71bQ62KTj9lerWE1VBMsY"></script>

